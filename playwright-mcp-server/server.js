// Minimal MCP server (Node/Express) for MSS QE Scripts Generator
// Runs on http://localhost:8000 and supports /mcp/inspect and /mcp/navigate
// Optionally honors a provider override forwarded by mcp_to_json via req.body.options.llm_provider

const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();
app.use(express.json());

// Resolve default provider from config/llm_config.json (fallback)
let defaultProvider = 'openrouter';
try {
  const cfgPath = path.join(__dirname, '..', '..', 'config', 'llm_config.json');
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
  if (cfg && typeof cfg.provider === 'string') defaultProvider = cfg.provider;
} catch (_) {
  // ignore if config file is missing; fallback remains 'openrouter'
}

// Health
app.get('/health', (_req, res) => res.json({ ok: true }));

// Inspect a single control on a page
app.post('/mcp/inspect', async (req, res) => {
  try {
    const { page, alias, start_url, existing, options } = req.body || {};
    const llmProvider = options?.llm_provider || process.env.LLM_PROVIDER || defaultProvider;

    // TODO: Implement real inspection logic here
    // - Optionally use llmProvider to choose which LLM or service to call
    // - Navigate to start_url, open target page, find control by alias, detect selector & metadata

    console.log('[inspect]', { page, alias, start_url, llmProvider });

    // Placeholder response; adjust fields as you enrich
    const response = {
      locator: existing?.locator || '#todo',
      controlType: existing?.type || 'Control',
      dataType: existing?.dataType || undefined,
      required: existing?.required ?? undefined,
      default: existing?.default ?? undefined,
      options: existing?.options || [],
    };

    return res.json(response);
  } catch (e) {
    console.error('[ERROR] inspect error:', e.message || e);
    // Return a valid response even on error to prevent client crashes
    return res.status(200).json({
      locator: '#error',
      controlType: 'Control',
      dataType: undefined,
      required: false,
      default: undefined,
      options: [],
      error: String(e.message || e)
    });
  }
});

// Optional navigate endpoint (not required by mcp_to_json, kept for completeness)
app.post('/mcp/navigate', async (req, res) => {
  try {
    const { usecase, userstory, start_url, options } = req.body || {};
    const llmProvider = options?.llm_provider || process.env.LLM_PROVIDER || defaultProvider;
    console.log('[navigate]', { start_url, llmProvider, usecase_len: usecase?.length, userstory_len: userstory?.length });
    // Return an empty action list by default
    return res.json({ actions: [] });
  } catch (e) {
    console.error('navigate error', e);
    return res.status(500).json({ error: String(e) });
  }
});

const PORT = process.env.PORT || 8000;
const server = app.listen(PORT, () => {
  console.log(`MCP server listening at http://localhost:${PORT}`);
});

// Handle server errors
server.on('error', (err) => {
  console.error('Server error:', err);
});

// Handle uncaught exceptions
process.on('uncaughtException', (err) => {
  console.error('Uncaught exception:', err);
  // Don't exit - keep server running
});

// Handle unhandled promise rejections
process.on('unhandledRejection', (reason, promise) => {
  console.error('Unhandled rejection at:', promise, 'reason:', reason);
  // Don't exit - keep server running
});

// Graceful shutdown
process.on('SIGINT', () => {
  console.log('\nShutting down MCP server...');
  server.close(() => {
    console.log('MCP server stopped');
    process.exit(0);
  });
});

