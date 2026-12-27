# Code Mode (Experimental)

Overview: https://developers.cloudflare.com/agents/tools/codemode/
API reference: https://developers.cloudflare.com/agents/tools/codemode/api-reference/

Code Mode lets LLMs write and execute JavaScript that orchestrates your tools, instead of calling them one at a time. The model emits a single async arrow function; it runs in an isolated Worker (V8 isolate) sandbox, and tool calls route back to the host over Workers RPC. Outbound `fetch()` is blocked by default.

Two integration paths exist:

1. **`createCodeTool` (AI SDK)** — the simple path: wrap your tools and get one AI SDK tool. Does not pause for approval.
2. **`createCodemodeRuntime()` + connectors** — the durable path: class-based connectors with on-demand discovery, durable approvals, rollback, and saved snippets.

## When to Use

| Scenario | Use Code Mode? |
|----------|----------------|
| Single tool call | No — standard tool calling is simpler |
| Chained tool calls with logic | Yes |
| Conditional logic across tools | Yes |
| High-cardinality MCP / OpenAPI surfaces | Yes — avoids token bloat |
| Simple Q&A chat | No |

## Package entry points

| Entry point | Purpose |
| --- | --- |
| `@cloudflare/codemode` | Runtime, connectors, Workers executor, utilities |
| `@cloudflare/codemode/ai` | AI SDK tool + connector adapter (`createCodeTool`) |
| `@cloudflare/codemode/mcp` | MCP server wrappers (`codeMcpServer`, `openApiMcpServer`) |
| `@cloudflare/codemode/tanstack-ai` | TanStack AI tool + adapter |
| `@cloudflare/codemode/browser` | Browser tool descriptor + iframe executor |
| `@cloudflare/codemode/vite` | Vite plugin exporting the runtime facet |

## Setup

### Wrangler config

```jsonc
{
  "worker_loaders": [{ "binding": "LOADER" }],
  "compatibility_flags": ["nodejs_compat"]
}
```

### Install

```bash
npm install @cloudflare/codemode agents ai zod   # AI SDK path
npm install @cloudflare/codemode                 # utilities only (no ai/zod peer dep)
```

## Path A — `createCodeTool` (simple)

```typescript
import { createCodeTool } from "@cloudflare/codemode/ai";
import { DynamicWorkerExecutor } from "@cloudflare/codemode";
import { streamText, tool } from "ai";
import { z } from "zod";

const tools = {
  getWeather: tool({
    description: "Get weather for a location",
    inputSchema: z.object({ location: z.string() }),
    execute: async ({ location }) => `Weather: ${location} 72°F`
  })
};

const executor = new DynamicWorkerExecutor({ loader: env.LOADER });
const codemode = createCodeTool({ tools, executor });

const result = streamText({ model, messages, tools: { codemode } });
```

## Path B — `createCodemodeRuntime()` + connectors (durable)

Connectors are class-based bridges. `McpConnector` wraps an MCP server (one method per tool); `OpenApiConnector` wraps an OpenAPI spec (one typed method per operation, derived host-side at zero prompt-token cost, with a low-level `request` escape hatch). See https://developers.cloudflare.com/agents/tools/codemode/openapi/.

```typescript
import {
  createCodemodeRuntime,
  DynamicWorkerExecutor,
  OpenApiConnector,
  type OpenApiRequestOptions
} from "@cloudflare/codemode";

class StripeConnector extends OpenApiConnector<Env> {
  name() { return "stripe"; }
  protected spec() { return stripeOpenApiSpec; }
  protected request(o: OpenApiRequestOptions) {
    return fetch(`https://api.stripe.com${o.path}`, {
      method: o.method ?? "GET",
      headers: { Authorization: `Bearer ${this.env.STRIPE_KEY}` },
      body: o.body ? JSON.stringify(o.body) : undefined
    }).then((r) => r.json());
  }
}

const runtime = createCodemodeRuntime({
  ctx: this.ctx,
  executor: new DynamicWorkerExecutor({ loader: this.env.LOADER }),
  connectors: [github, repoApi, stripe]
});

// the model gets a single tool
const result = streamText({ model, messages, tools: { codemode: runtime.tool() } });
```

Inside the sandbox, connectors appear as namespaced globals with on-demand discovery:

```typescript
const matches = await codemode.search("list pull requests");   // discovery
const docs = await codemode.describe("github.list_pull_requests");
const prs = await github.list_pull_requests({ owner: "cloudflare", repo: "agents" });
```

## Durable approvals, rollback, snippets

- **Approval** — connector tools with `requiresApproval: true` pause the run; the host resolves via `runtime.approve({ executionId })` / `runtime.reject({ seq, executionId })`.
- **Rollback** — per-tool `revert` functions + `runtime.rollback({ executionId })`.
- **Snippets** — promote a completed run to a reusable named script (`runtime.saveSnippet`); the model re-runs it via `codemode.run(name)`.

## Network isolation

```typescript
const executor = new DynamicWorkerExecutor({
  loader: env.LOADER,
  globalOutbound: null            // default — fully isolated
  // globalOutbound: env.MY_SERVICE   // route through a Fetcher
});
```

## Limitations

- Experimental — API may change (0.x; breaking changes possible)
- `createCodeTool` excludes `needsApproval` tools (it does not pause); use the runtime + connectors for durable approval
- JavaScript execution only
- Requires Workers `worker_loaders` binding (Dynamic Workers)

## Docs

- Durable runtime: https://developers.cloudflare.com/agents/tools/codemode/durable-runtime/
- OpenAPI connector: https://developers.cloudflare.com/agents/tools/codemode/openapi/
- MCP connector: https://developers.cloudflare.com/agents/tools/codemode/mcp/
