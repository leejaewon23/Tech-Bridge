import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, resolve } from 'node:path'

const scriptDir = dirname(fileURLToPath(import.meta.url))
const homeViewPath = resolve(scriptDir, '../src/views/HomeView.vue')
const source = readFileSync(homeViewPath, 'utf8')

const communityRule = source.match(/\.panel-community\s*\{(?<body>[^}]*)\}/)
const desktopCommunitySpansAllColumns = /grid-column\s*:\s*span\s+2/.test(communityRule?.groups?.body || '')

const checks = [
  {
    name: 'community panel does not force the brief card onto a new row',
    pass: !desktopCommunitySpansAllColumns,
  },
  {
    name: 'dashboard grid uses dense placement for bottom-card gap filling',
    pass: /\.dashboard-grid\s*\{[^}]*grid-auto-flow\s*:\s*dense/s.test(source),
  },
  {
    name: 'community card list collapses to one column in its dashboard column',
    pass: /\.community-grid\s*\{[^}]*grid-template-columns\s*:\s*1fr/s.test(source),
  },
]

const failures = checks.filter((check) => !check.pass)

if (failures.length) {
  console.error('Home layout verification failed:')
  for (const failure of failures) console.error(`- ${failure.name}`)
  process.exit(1)
}

console.log('Home layout verification passed.')
