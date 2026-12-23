import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import type { AddressInfo } from 'node:net';
import { test } from 'node:test';
import { createApp } from '../../src/app.ts';
import { readSharedFiles } from '../../src/shared-files.ts';
import { readSkills } from '../../src/skills.ts';

interface ListedSkill {
    uri: string;
    frontmatter: {
        name: string;
        description: string;
        metadata?: Record<string, string>;
    };
    resources: { uri: string; digest: string; size: number }[];
}

await test('skills', async (t) => {
    const app = createApp({
        skills: await readSkills(),
        sharedFiles: await readSharedFiles(),
    }).listen(0, '127.0.0.1');
    await new Promise((resolve) => app.once('listening', resolve));
    t.after(() => new Promise((resolve) => app.close(resolve)));
    const { port } = app.address() as AddressInfo;

    async function ask<Result>(method: string, params = {}): Promise<Result> {
        const response = await fetch(`http://127.0.0.1:${port}/mcp`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                Accept: 'application/json, text/event-stream',
            },
            body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, params }),
        });
        const body = (await response.json()) as { result?: Result };
        assert.ok(body.result, JSON.stringify(body));

        return body.result;
    }

    const { skills } = await ask<{ skills: ListedSkill[] }>('skills/list');

    await t.test('each skill is listed with its files', () => {
        const skill = skills.find(
            ({ frontmatter }) =>
                frontmatter.name === 'financial-performance-review',
        );

        assert.ok(skill);
        assert.ok(
            skill.resources.some(({ uri }) =>
                uri.endsWith('/references/splits.md'),
            ),
        );
    });

    await t.test('every file listed can be read as it was listed', async () => {
        for (const { uri, digest, size } of skills.flatMap(
            ({ resources }) => resources,
        )) {
            const { contents } = await ask<{ contents: { text: string }[] }>(
                'resources/read',
                { uri },
            );
            const text = contents[0]!.text;

            assert.equal(Buffer.byteLength(text), size, uri);
            assert.equal(
                `sha256:${createHash('sha256').update(text).digest('hex')}`,
                digest,
                uri,
            );
        }
    });

    await t.test('shared files are listed and read as listed', async () => {
        const { resources } = await ask<{
            resources: { uri: string; _meta?: Record<string, string> }[];
        }>('resources/list');
        const standards = resources.find(
            ({ uri }) => uri === 'shared://analysis-standards.md',
        );
        assert.ok(standards);

        const { contents } = await ask<{ contents: { text: string }[] }>(
            'resources/read',
            { uri: standards.uri },
        );
        assert.equal(
            `sha256:${createHash('sha256').update(contents[0]!.text).digest('hex')}`,
            standards._meta?.['vera/digest'],
        );

        for (const { frontmatter } of skills) {
            for (const name of frontmatter.metadata?.['shared']?.split(' ') ??
                []) {
                assert.ok(
                    resources.some(({ uri }) => uri === `shared://${name}`),
                    `${frontmatter.name} names ${name}`,
                );
            }
        }
    });

    await t.test(
        'every file a guide points to is part of its skill',
        async () => {
            for (const { uri, resources } of skills) {
                const root = uri.slice(0, -'SKILL.md'.length);
                const paths = resources.map((file) =>
                    file.uri.slice(root.length),
                );

                for (const path of paths.filter((name) =>
                    name.endsWith('.md'),
                )) {
                    const { contents } = await ask<{
                        contents: { text: string }[];
                    }>('resources/read', { uri: root + path });
                    const mentioned = contents[0]!.text.matchAll(
                        /`((?:references|scripts)\/[\w./-]+\.\w+)`/g,
                    );

                    for (const [, file] of mentioned) {
                        assert.ok(
                            paths.includes(file!),
                            `${path} mentions ${file}`,
                        );
                    }
                }
            }
        },
    );
});
