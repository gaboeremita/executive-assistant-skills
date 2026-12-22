import express from 'express';
import type { Express } from 'express';
import type { SkillCatalog } from '@modelcontextprotocol/server/ext/skills';
import { createMcpRouter } from './mcp-routes.ts';
import type { SharedFile } from './shared-files.ts';

/**
 * Builds the Express app that serves the skills and the files they share, without
 * starting it.
 */
export function createApp({
    skills,
    sharedFiles,
}: {
    skills: SkillCatalog;
    sharedFiles: SharedFile[];
}): Express {
    const app = express();
    app.use(express.json());

    app.get('/health', (_request, response) => {
        response.json({ status: 'ok' });
    });

    app.use('/mcp', createMcpRouter(skills, sharedFiles));

    return app;
}
