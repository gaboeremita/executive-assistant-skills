import express from 'express';
import type { Express } from 'express';
import type { SkillCatalog } from '@modelcontextprotocol/server/ext/skills';
import { createMcpRouter } from './mcp-routes.ts';

/**
 * Builds the Express app that serves the skills, without starting it.
 */
export function createApp({ skills }: { skills: SkillCatalog }): Express {
    const app = express();
    app.use(express.json());

    app.get('/health', (_request, response) => {
        response.json({ status: 'ok' });
    });

    app.use('/mcp', createMcpRouter(skills));

    return app;
}
