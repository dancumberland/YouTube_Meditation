# Visualization Tools

Interactive web visualizations for client presentations and internal planning.

---

## Live Deployments

| Tool | Stable URL | Purpose |
|------|------------|---------|
| **Keyword Visualizer** | https://keyword-visualizer-blue.vercel.app | Interactive keyword strategy map with hub/spoke clusters |
| **Pipeline Visualizer** | https://pipeline-visualizer-bice.vercel.app | Content production pipeline flow (v3.1) with agent + human checkpoints |

---

## Keyword Visualizer

**Path**: `tools/keyword-visualizer/`

Interactive visualization of keyword strategy architecture:
- 200+ articles organized in hub/spoke clusters
- Click to expand/collapse topic groups
- Visual hierarchy showing pillar pages and supporting content
- Stats showing total keywords, clusters, and coverage

**Use for**: Client presentations, content planning sessions, demonstrating content architecture strategy.

---

## Pipeline Visualizer

**Path**: `tools/pipeline-visualizer/`

Static flow diagram of the 8-agent content production pipeline:
- Shows all 6 phases from research to publication
- Highlights "Agent + API" integration points
- Shows human-in-the-loop checkpoints (review gates)
- Animated orchestration rail showing AI coordination

**Use for**: Explaining the content system to clients, sales presentations, process documentation.

---

## Local Development

Both visualizers are single HTML files with embedded CSS/JS. To run locally:

```bash
# Open in browser
open tools/keyword-visualizer/index.html
open tools/pipeline-visualizer/index.html
```

---

## Deployment to Vercel

Both visualizers are deployed to Vercel as static sites.

### Prerequisites

1. Install Vercel CLI: `npm i -g vercel`
2. Login: `vercel login` (uses browser authentication)

### Deploy Commands

```bash
# Keyword Visualizer
cd tools/keyword-visualizer
vercel --prod --yes

# Pipeline Visualizer
cd tools/pipeline-visualizer
vercel --prod --yes
```

### Vercel Project Structure

Each visualizer has its own Vercel project. First deployment will prompt to link or create a project.

**Stable URLs** (alias URLs that don't change between deployments):
- Keyword: `keyword-visualizer-blue.vercel.app`
- Pipeline: `pipeline-visualizer-bice.vercel.app`

### Checking Deployment Status

```bash
# Inspect most recent deployment
vercel inspect <deployment-url>

# List recent deployments
vercel ls
```

---

## Branding

Both visualizers include the DC Labs logo (`logo.png`) in the upper left corner.

---

## Creating Client-Specific Versions

### Keyword Visualizer (Custom Per Client)

The Keyword Visualizer displays a client's keyword strategy as an interactive hub-and-spoke diagram. Each client gets their own customized version.

#### When to Create

Build the client Keyword Visualizer **after**:
- [ ] Keyword Research Foundation complete (`ClientData/Keywords/Keyword_Research_Foundation.md`)
- [ ] Hub/spoke architecture defined with clusters and spoke keywords
- [ ] Client has approved keyword strategy

#### How to Customize

1. **Copy the template**:
   ```bash
   cp -r tools/keyword-visualizer/ tools/keyword-visualizer-[client]/
   ```

2. **Edit `index.html`** - Find the `keywordData` object (around line 150-300) and update:

   ```javascript
   const keywordData = {
     hubs: [
       {
         id: 'hub1',
         label: '[Topic Cluster 1]',
         searchVolume: 5000,
         articles: 25
       },
       {
         id: 'hub2',
         label: '[Topic Cluster 2]',
         searchVolume: 3500,
         articles: 18
       }
       // Add more hubs for each topic cluster
     ],
     spokes: [
       {
         id: 'spoke1',
         hubId: 'hub1',
         label: '[Long-tail Keyword]',
         searchVolume: 500,
         difficulty: 35,
         status: 'published' // or 'planned', 'draft'
       }
       // Add spokes for each supporting article
     ]
   };
   ```

3. **Update metadata** in the `<head>` section:
   - Change page title to client name
   - Remove any Fruitful/example branding
   - Keep DC Labs logo if appropriate

4. **Test locally**:
   ```bash
   open tools/keyword-visualizer-[client]/index.html
   ```

5. **Deploy to Vercel**:
   ```bash
   cd tools/keyword-visualizer-[client]
   vercel --prod --yes
   ```

6. **Set custom domain** (optional):
   ```bash
   vercel alias set <deployment-url> keyword-visualizer-[client].vercel.app
   ```

#### Data Sources

Pull keyword data from:
- `ClientData/Keywords/Keyword_Research_Foundation.md` - Hub topics and spoke keywords
- `ClientData/Keywords/KeywordTracking/keyword_tracker.db` - Article status (published/planned)
- DataForSEO or similar - Search volumes and difficulty scores

### Pipeline Visualizer (Universal)

The Pipeline Visualizer shows the 8-agent content production process. This is **universal** - the same for all clients since the pipeline doesn't change.

**Use the standard version**: `https://pipeline-visualizer-bice.vercel.app`

No customization needed unless:
- Client wants white-labeled version without DC Labs branding
- Pipeline has been modified for this specific client

---

## Visualizer Build Checklist

Use this checklist when setting up visualizers for a new client:

### Keyword Visualizer
- [ ] Keyword strategy complete and approved
- [ ] Hub/spoke architecture defined
- [ ] Copy template to `tools/keyword-visualizer-[client]/`
- [ ] Update `keywordData` object with client keywords
- [ ] Remove example/Fruitful branding
- [ ] Test locally
- [ ] Deploy to Vercel
- [ ] Add deployment URL to client deliverables

### Pipeline Visualizer
- [ ] Confirm standard version is appropriate (no pipeline customization)
- [ ] Share standard URL with client: `https://pipeline-visualizer-bice.vercel.app`
- [ ] OR create custom version if white-labeling required
