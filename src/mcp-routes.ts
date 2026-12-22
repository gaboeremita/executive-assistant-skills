import { NodeStreamableHTTPServerTransport } from '@modelcontextprotocol/node';
import { McpServer } from '@modelcontextprotocol/server';
import type { SkillCatalog } from '@modelcontextprotocol/server/ext/skills';
import { Router } from 'express';

/**
 * The MCP endpoint. It keeps no sessions: each request gets a server of its
 * own, which offers the skills and nothing else.
 */
export function createMcpRouter(skills: SkillCatalog): Router {
    const router = Router();

    router.post('/', async (request, response) => {
        const server = new McpServer(
            { name: 'vera-strategic-advisor-skills', version: '1.0.0' },
            { extensions: [skills] },
        );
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
