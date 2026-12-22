import { NodeStreamableHTTPServerTransport } from '@modelcontextprotocol/node';
import { McpServer } from '@modelcontextprotocol/server';
import type { SkillCatalog } from '@modelcontextprotocol/server/ext/skills';
import { Router } from 'express';
import type { SharedFile } from './shared-files.ts';

/**
 * The MCP endpoint. It keeps no sessions: each request gets a server of its
 * own, which offers the skills and the files they share.
 */
export function createMcpRouter(
    skills: SkillCatalog,
    sharedFiles: SharedFile[],
): Router {
    const router = Router();

    router.post('/', async (request, response) => {
        const server = new McpServer(
            { name: 'executive-assistant-skills', version: '1.0.0' },
            { extensions: [skills] },
        );

        for (const { name, uri, text, digest } of sharedFiles) {
            server.registerResource(
                name,
                uri,
                { mimeType: 'text/markdown', _meta: { 'vera/digest': digest } },
                () => ({ contents: [{ uri, text }] }),
            );
        }

        const transport = new NodeStreamableHTTPServerTransport({
            sessionIdGenerator: undefined,
            enableJsonResponse: true,
        });

        response.on('close', () => {
            void transport.close();
            void server.close();
        });

        await server.connect(transport);
        await transport.handleRequest(request, response, request.body);
    });

    router.all('/', (_request, response) => {
        response.status(405).set('Allow', 'POST').json({ message: 'Use POST' });
    });

    return router;
}
