import fs from 'node:fs';import {execFileSync} from 'node:child_process';import assert from 'node:assert/strict';
const required=['README.md','CONTRIBUTING.md','SECURITY.md','.github/CODEOWNERS','.github/dependabot.yml','.github/ISSUE_TEMPLATE/bug.yml','.github/ISSUE_TEMPLATE/feature.yml'];
for(const file of required)assert(fs.statSync(file).size>0,`Missing policy: ${file}`);
const forbidden=/(^|\/)(\.env(?!\.example$)[^/]*|id_rsa|id_ed25519|hosts\.yml|admin-password[^/]*|credentials[^/]*\.json|.*\.pem|.*\.key|.*\.sql\.gz|.*\.dump)$/i;
const paths=execFileSync('git',['ls-files','-z','--cached'],{encoding:'utf8'}).split('\0').filter(Boolean);
for(const p of paths){assert(!forbidden.test(p),`Sensitive file blocked: ${p}`);if(!fs.existsSync(p))continue;assert(!fs.lstatSync(p).isSymbolicLink(),`Symlink not allowed: ${p}`);if(p.startsWith('.github/workflows/')&&/\.ya?ml$/.test(p)){const text=fs.readFileSync(p,'utf8');assert(!/pull_request_target\s*:/.test(text),`Privileged PR workflow blocked: ${p}`);assert(!/runs-on:.*self-hosted/.test(text),`Production runner blocked: ${p}`);for(const m of text.matchAll(/uses:\s+([^\s#]+)/g))if(!m[1].startsWith('./'))assert(/@[a-f0-9]{40}$/.test(m[1]),`Unpinned action: ${m[1]}`)}}
console.log(`Repository policy passed: ${paths.length} tracked files`);
