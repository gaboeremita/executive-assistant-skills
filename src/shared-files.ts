import { createHash } from 'node:crypto';
import { readdir, readFile } from 'node:fs/promises';

const FOLDER = new URL('../shared/', import.meta.url);

/**
 * A guide that several skills use. A skill names it under `metadata.shared` in
 * the header of its SKILL.md.
 */
export interface SharedFile {
    name: string;
    uri: string;
    text: string;
    digest: string;
}

export async function readSharedFiles(): Promise<SharedFile[]> {
    const names = await readdir(FOLDER);

    return Promise.all(
        names
            .filter((name) => name.endsWith('.md'))
            .map(async (name) => {
                const text = await readFile(new URL(name, FOLDER), 'utf8');

                return {
                    name,
                    uri: `shared://${name}`,
                    text,
                    digest: `sha256:${createHash('sha256').update(text).digest('hex')}`,
                };
            }),
    );
}
