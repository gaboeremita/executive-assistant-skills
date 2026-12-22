import { fileURLToPath } from 'node:url';
import { loadSkills } from '@modelcontextprotocol/server/ext/skills/node';

const FOLDER = fileURLToPath(new URL('../skills', import.meta.url));

/**
 * Reads every skill in the skills folder, and fails on one that breaks the
 * format.
 */
export const readSkills = () => loadSkills(FOLDER, { strict: true });
