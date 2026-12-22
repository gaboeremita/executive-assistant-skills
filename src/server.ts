import { createApp } from './app.ts';
import { readSharedFiles } from './shared-files.ts';
import { readSkills } from './skills.ts';

const port = Number(process.env.PORT ?? 3002);
// The skills need no token, so by default only this machine reaches them.
const host = process.env.HOST ?? '127.0.0.1';

createApp({
    skills: await readSkills(),
    sharedFiles: await readSharedFiles(),
}).listen(port, host, () => {
    console.log(`Skills server listening on port ${port}`);
});
