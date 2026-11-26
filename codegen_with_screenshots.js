#!/usr/bin/env node

// Enhanced Playwright manual recorder (Learn Mode) that:
//  - Accepts --project and --scenario (and optional --url)
//  - Launches a firefox browser for manual interaction
//  - Records user actions + navigation as JSON events:
//      <project>/raw_logs/app_json_<scenario>.json
//  - Captures screenshots alongside the events into:
//      <project>/raw_logs/app_json_<scenario>_screens/step_XXX_*.png
//
// Enhancements:
//  - Captures rich DOM metadata per snap: labels, readonly, required, hidden/visible,
//    computed/display-only fields, data constraints, inferred field types, dynamic presence.
//  - Captures popup/message semantics: modals, toasts, inline errors, banners, success msgs.
//  - Captures human intent via hotkeys + context menu + floating panel:
//      Shift+Click, DoubleClick, RightClick menu, Marking mode toggle.
//  - Stores into backward-compatible JSON with new top-level Learn fields
//    and learn_enriched block.
//
// One manual run => JSON log + screenshots (no separate codegen run required).

const { firefox } = require('playwright');
const fs = require('fs');
const path = require('path');

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const key = a.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i++;
      } else {
        args[key] = true;
      }
    }
  }
  return args;
}

(async () => {
  const args = parseArgs(process.argv.slice(2));
  const project = args.project || 'banking_app';
  const scenario = args.scenario || 's001';
  let rawUrl = (args.url || 'http://localhost:3000').trim();
  if (/^htps:\/\//i.test(rawUrl)) {
    console.warn(`[warn] Auto-correcting typo in URL protocol: "${rawUrl}" -> "https://${rawUrl.slice(7)}"`);
    rawUrl = rawUrl.replace(/^htps:\/\//i, 'https://');
  } else if (!/^https?:\/\//i.test(rawUrl)) {
    console.warn(`[warn] Missing protocol in URL, defaulting to https://: "${rawUrl}"`);
    rawUrl = 'https://' + rawUrl;
  }
  const baseUrl = rawUrl;

  const projectRoot = path.resolve(process.cwd(), project);
  const rawLogsDir = path.join(projectRoot, 'raw_logs');
  const jsonFile = path.join(rawLogsDir, `app_json_${scenario}.json`);
  const screensDir = path.join(rawLogsDir, `app_json_${scenario}_screens`);
  fs.mkdirSync(screensDir, { recursive: true });

  console.log(`[info] Project root: ${projectRoot}`);
  console.log(`[info] Screenshots dir: ${screensDir}`);
  console.log(`[info] JSON log file: ${jsonFile}`);

  let browser;
  let context;
  let page;  // kept for backward compatibility
  let snapIndex = 1;
  let step = 1;
  const events = [];

  // ========== MULTI-PAGE TRACKING ==========
  // Track all open pages and which one is currently active
  const allPages = [];
  let activePage = null;
  let pageCounter = 0;  // For unique page IDs

  // v2 keeps full page state only at meaningful boundaries.  Individual
  // interactions carry a compact target/focus delta instead of cloning the
  // complete document over and over.
  const keyframes = [];
  let currentKeyframeId = null;
  let lastKnownPathname = '';
  let lastKnownRoute = '';
  let lastDomHash = '';

  // Human intent marks gathered from in-page UX
  const humanMarks = {
    verification_marks: [],
    popup_marks: [],
    mandatory_marks: [],
    business_rule_marks: [],
    navigation_marks: []
  };

  let finished = false;

  // ========== FINALIZE FUNCTION (must be defined early for page close handler) ==========
  async function finalize(reason) {
    if (finished) return;
    finished = true;
    try {
      fs.mkdirSync(rawLogsDir, { recursive: true });

      const unifiedCatalog = {};
      const controlsByPage = {};
      for (const keyframe of keyframes) {
        const pageName = keyframe.pathname || keyframe.url || keyframe.keyframe_id;
        controlsByPage[pageName] = [];
        for (const [key, control] of Object.entries(keyframe.catalog || {})) {
          if (!unifiedCatalog[key]) unifiedCatalog[key] = control;
          controlsByPage[pageName].push(key);
        }
      }

      // Backwards-compatible legacy structures for older downstream modules (Risk 1 fix)
      const legacySnapshots = keyframes.map(kf => ({
        locationPathname: kf.pathname || '',
        url: kf.url || '',
        documentTitle: kf.document_title || '',
        dom_metadata: kf.catalog || {},
        display_fields: kf.display_fields || [],
        popups: kf.popups || [],
        inline_errors: kf.inline_errors || [],
        readonly_fields: kf.readonly_fields || [],
        mandatory_fields: kf.mandatory_fields || []
      }));
      const flatDisplayFields = [];
      const flatPopups = [];
      const flatInlineErrors = [];
      keyframes.forEach(kf => {
        if (Array.isArray(kf.display_fields)) flatDisplayFields.push(...kf.display_fields);
        if (Array.isArray(kf.popups)) flatPopups.push(...kf.popups);
        if (Array.isArray(kf.inline_errors)) flatInlineErrors.push(...kf.inline_errors);
      });

      const payload = {
        schema_version: '2.0',
        project,
        scenario,
        recorded_at: new Date().toISOString(),
        stats: {
          total_events: events.length,
          total_keyframes: keyframes.length,
          total_deltas: events.filter(event => event.delta).length,
          total_screenshots: snapIndex - 1
        },
        events,
        keyframes,
        deduplicated_catalog: unifiedCatalog,
        deduplicated_catalog_index: {
          screens: Object.keys(controlsByPage),
          total_unique_controls: Object.keys(unifiedCatalog).length,
          controls_by_page: controlsByPage
        },
        display_fields: flatDisplayFields,
        popups: flatPopups,
        inline_errors: flatInlineErrors,
        dom_metadata: legacySnapshots.map(s => s.dom_metadata),
        learn_enriched: {
          is_delta_encoded: true,
          human_marks: humanMarks,
          human_marked_verifications: humanMarks.verification_marks,
          dom_metadata: legacySnapshots,
          events: events
        }
      };

      fs.writeFileSync(jsonFile, JSON.stringify(payload), 'utf-8');
      console.log(`[info] Saved optimized v2.0 JSON log with ${keyframes.length} keyframes and ${events.length} events to ${jsonFile} [reason=${reason}]`);
    } catch (e) {
      console.error('[error] Failed to save JSON log:', e.message || e);
    }
  }

  // ========== HELPER: Get current active page for operations ==========
  function getCurrentPage() {
    return activePage || page;
  }

  async function snap(reason, label, eventPayload) {
    const currentPage = getCurrentPage();
    if (!currentPage) return;

    const safeLabel = (label || reason || 'snap')
      .toString()
      .replace(/[^a-zA-Z0-9]+/g, '_')
      .slice(0, 40) || 'snap';

    const fileName = `step_${String(step).padStart(3, '0')}_${safeLabel}.png`;
    const filePath = path.join(screensDir, fileName);

    try {
      await currentPage.screenshot({ path: filePath, fullPage: true });

      const event = Object.assign(
        {
          reason,
          label: safeLabel,
          screenshot: `app_json_${scenario}_screens/${fileName}`,
          step,
          timestamp: new Date().toISOString(),
          url: currentPage.url()
        },
        eventPayload || {}
      );
      events.push(event);

      // This preliminary pass is deliberately tiny: it decides whether the
      // expensive full catalog is justified and captures the P-frame context.
      let frame;
      try {
        frame = await currentPage.evaluate((payload) => {
        const doc = document;
        const pathname = window.location.pathname || '/';
        const hash = window.location.hash || '';
        const routeKey = pathname + (hash ? (hash.startsWith('#') ? hash : '#' + hash) : '');
        const interactiveCount = doc.querySelectorAll('input, button, select, textarea, a, [role="button"], [role="dialog"]').length;
        const formCount = doc.querySelectorAll('form').length;
        const bodyClass = doc.body ? String(doc.body.className || '') : '';
        const active = doc.activeElement;
        const text = (node) => (node && (node.innerText || node.textContent || '') || '').trim().replace(/\s+/g, ' ').slice(0, 200);
        const nodeMeta = (node) => {
          if (!node || node.nodeType !== 1) return null;
          const tag = node.tagName.toLowerCase();
          const id = node.id || '';
          const name = node.getAttribute('name') || '';
          const testId = node.getAttribute('data-testid') || node.getAttribute('data-test') || node.getAttribute('data-qa') || '';
          const selector = testId ? `[data-testid="${testId}"]` : id ? `#${CSS.escape(id)}` : name ? `${tag}[name="${name}"]` : '';
          return { tag, id, name, role: node.getAttribute('role') || '', label: node.getAttribute('aria-label') || node.getAttribute('placeholder') || text(node), selector, value: /password/i.test(node.type || '') ? '[REDACTED]' : (node.value || '') };
        };
        const target = payload && payload.selector ? (() => { try { return doc.querySelector(payload.selector); } catch { return null; } })() : active;
        const activeStep = (doc.querySelector('.k-step-current, .k-state-selected, .wizard-step.active, [aria-current="step"], .current-step')?.textContent || '').trim().slice(0, 50);
        const hasDialog = !!doc.querySelector('[role="dialog"], .modal.show, .modal.in, .popup, [aria-modal="true"]');
        return {
          pathname,
          routeKey,
          activeStep,
          hasDialog,
          domHash: `${routeKey}::${interactiveCount}::${formCount}::${activeStep}::${hasDialog ? 'dlg' : 'nodlg'}`,
          interactiveCount,
          target: nodeMeta(target),
          activeElement: nodeMeta(active)
        };
        }, event);
      } catch (e) {
        // Navigation can destroy the execution context between screenshot and
        // evaluation.  Preserve the event and force a later safe keyframe.
        console.warn('[warn] Delta context capture failed:', e.message || e);
        let pathname = '/';
        let routeKey = '/';
        try {
          const u = new URL(event.url);
          pathname = u.pathname || '/';
          routeKey = pathname + (u.hash || '');
        } catch { /* keep fallback */ }
        frame = { pathname, routeKey, activeStep: '', hasDialog: false, domHash: '', interactiveCount: 0, target: null, activeElement: null };
      }
      const previousCount = Number((lastDomHash.split('::')[1] || 0));
      const previousRoute = lastDomHash.split('::')[0] || '';
      const previousStep = lastDomHash.split('::')[3] || '';
      const previousDlg = lastDomHash.split('::')[4] || '';

      const routeChanged = frame.routeKey && frame.routeKey !== previousRoute;
      const stepChanged = frame.activeStep && frame.activeStep !== previousStep;
      const dialogAppeared = frame.hasDialog && previousDlg !== 'dlg';
      const structuralShift = previousCount > 0 && Math.abs(frame.interactiveCount - previousCount) / previousCount >= 0.10;
      const isNavAction = /submit|next|continue|finish|step|tab|wizard/i.test(String(event.label || event.reason || ''));
      const needsKeyframe = !currentKeyframeId || routeChanged || stepChanged || dialogAppeared || structuralShift || (isNavAction && frame.interactiveCount !== previousCount);

      if (!needsKeyframe) {
        event.keyframe_ref = currentKeyframeId;
        event.target = frame.target || frame.activeElement || null;
        event.delta = { active_element: frame.activeElement };
      }

      // Full catalog capture happens for I-frames only.
      if (needsKeyframe) try {
        const snapshot = await currentPage.evaluate((ev) => {
          const doc = document;
          const url = ev && ev.url ? ev.url : window.location.href;
          const title = doc.title || '';
          const pathname = window.location.pathname || '';

          // ---------- helpers ----------
          const isVisible = (el) => {
            if (!el) return false;
            const style = window.getComputedStyle(el);
            if (style.display === 'none' || style.visibility === 'hidden' || style.opacity === '0')
              return false;
            const rect = el.getBoundingClientRect();
            return rect.width > 0 && rect.height > 0;
          };

          const norm = (s) =>
            (s || '')
              .toString()
              .trim()
              .replace(/\s+/g, ' ')
              .toLowerCase();

          const normalizeKey = (s) =>
            norm(s)
              .replace(/[^a-z0-9]+/g, '_')
              .replace(/^_+|_+$/g, '')
              .slice(0, 60);

          const getLabelFor = (el) => {
            if (!el) return '';
            const aria = el.getAttribute('aria-label') || el.getAttribute('aria-labelledby');
            if (aria) {
              if (aria.includes(' ')) {
                // aria-labelledby list
                const ids = aria.split(/\s+/);
                const texts = ids.map(id => {
                  const n = doc.getElementById(id);
                  return n ? (n.textContent || '').trim() : '';
                }).filter(Boolean);
                if (texts.length) return texts.join(' ');
              } else {
                const n = doc.getElementById(aria);
                if (n && n.textContent) return n.textContent.trim();
              }
              return aria;
            }

            const id = el.id;
            if (id) {
              const lbl = doc.querySelector(`label[for="${CSS.escape(id)}"]`);
              if (lbl && lbl.textContent) return lbl.textContent.trim();
            }

            // closest label
            const closestLabel = el.closest('label');
            if (closestLabel && closestLabel.textContent) return closestLabel.textContent.trim();

            // placeholder fallback
            const ph = el.getAttribute('placeholder');
            if (ph) return ph.trim();

            // sibling / parent text heuristic
            const parent = el.parentElement;
            if (parent) {
              const sibText = Array.from(parent.childNodes)
                .filter(n => n !== el && n.nodeType === Node.TEXT_NODE)
                .map(n => (n.textContent || '').trim())
                .join(' ');
              if (sibText) return sibText.trim();
            }

            return '';
          };

          const inferFieldType = (el) => {
            const tag = (el.tagName || '').toLowerCase();
            const typeAttr = (el.getAttribute('type') || '').toLowerCase();
            const role = (el.getAttribute('role') || '').toLowerCase();
            const inputMode = (el.getAttribute('inputmode') || '').toLowerCase();

            if (tag === 'select' || role === 'listbox') return 'dropdown';
            if (typeAttr === 'checkbox' || role === 'checkbox') return 'checkbox';
            if (typeAttr === 'radio' || role === 'radio') return 'radio';
            if (tag === 'textarea') return 'textarea';
            if (typeAttr === 'date') return 'date';
            if (typeAttr === 'datetime-local') return 'datetime';
            if (typeAttr === 'number' || inputMode === 'numeric') return 'number';

            const name = norm(el.name || el.id || getLabelFor(el));
            if (/amount|currency|price|rs|usd|inr|eur/.test(name)) return 'currency';
            if (/date|dob|day|month|year/.test(name)) return 'date';

            return 'text';
          };

          const cssPath = (el) => {
            try {
              if (!el || !(el instanceof Element)) return null;
              const parts = [];
              let node = el;
              while (node && node.nodeType === 1 && parts.length < 6) {
                let part = node.nodeName.toLowerCase();
                if (node.id) {
                  part += `#${node.id}`;
                  parts.unshift(part);
                  break;
                } else {
                  const cls = (node.className || '').toString().trim().split(/\s+/).filter(Boolean);
                  if (cls.length) part += `.${cls.slice(0, 2).join('.')}`;
                  const parent = node.parentElement;
                  if (parent) {
                    const siblings = Array.from(parent.children).filter(c => c.nodeName === node.nodeName);
                    if (siblings.length > 1) {
                      const idx = siblings.indexOf(node) + 1;
                      part += `:nth-of-type(${idx})`;
                    }
                  }
                }
                parts.unshift(part);
                node = node.parentElement;
              }
              return parts.join(' > ');
            } catch {
              return null;
            }
          };

          // ---------- locator strategy capture (compact; mirrors clientSideScript) ----------
          const isUnstableValue = (v) => {
            if (!v) return true;
            const s = String(v).trim();
            if (!s) return true;
            if (/^:r[0-9a-z]+:$/i.test(s)) return true;
            if (/^mui-\d+$/i.test(s)) return true;
            if (/^(css|emotion|sc)-[a-z0-9]{4,}$/i.test(s)) return true;
            if (/^[a-f0-9]{8,}$/i.test(s)) return true;
            if (/^[a-z0-9]{1,3}-[a-z0-9]{6,}$/i.test(s)) return true;
            return false;
          };
          const implicitRole = (el) => {
            const tag = (el.tagName || '').toLowerCase();
            const type = (el.getAttribute('type') || '').toLowerCase();
            if (tag === 'button') return 'button';
            if (tag === 'a' && el.hasAttribute('href')) return 'link';
            if (tag === 'select') return 'combobox';
            if (tag === 'textarea') return 'textbox';
            if (tag === 'input') {
              if (type === 'submit' || type === 'button' || type === 'reset') return 'button';
              if (type === 'checkbox') return 'checkbox';
              if (type === 'radio') return 'radio';
              if (['text','email','tel','url','search','password','number',''].includes(type)) return 'textbox';
            }
            return '';
          };
          const absXPath = (el) => {
            try {
              if (!el || el.nodeType !== 1) return null;
              const parts = [];
              let node = el;
              while (node && node.nodeType === 1 && node !== doc.documentElement) {
                const tag = node.nodeName.toLowerCase();
                let idx = 1; let sib = node.previousElementSibling;
                while (sib) { if (sib.nodeName === node.nodeName) idx++; sib = sib.previousElementSibling; }
                parts.unshift(`${tag}[${idx}]`);
                node = node.parentElement;
              }
              return '/html/' + parts.join('/');
            } catch { return null; }
          };
          const anchoredXPaths = (el) => {
            const found = [];
            try {
              const tail = [];
              let node = el;
              while (node && node.nodeType === 1 && node !== doc.documentElement) {
                const tag = node.nodeName.toLowerCase();
                let idx = 1; let sib = node.previousElementSibling;
                while (sib) { if (sib.nodeName === node.nodeName) idx++; sib = sib.previousElementSibling; }
                if (node !== el) {
                  const atid = node.getAttribute('data-testid') || node.getAttribute('data-test-id');
                  const aid = node.getAttribute('id');
                  if (atid && !isUnstableValue(atid)) found.push({ attr: 'data-testid', val: atid, tail: tail.slice() });
                  else if (aid && !isUnstableValue(aid)) found.push({ attr: 'id', val: aid, tail: tail.slice() });
                }
                tail.unshift(`${tag}[${idx}]`);
                node = node.parentElement;
              }
            } catch { /* ignore */ }
            return found.slice(0, 2).map(a => ({
              value: `//*[@${a.attr}=${JSON.stringify(a.val)}]` + (a.tail.length ? '/' + a.tail.join('/') : ''),
              anchor: a.val,
            }));
          };
          const collectRawStrategies = (el) => {
            const list = [];
            if (!el || el.nodeType !== 1) return list;
            const tag = (el.tagName || '').toLowerCase();
            const push = (type, value, extra) => {
              if (value === null || value === undefined) return;
              const v = String(value).trim();
              if (!v) return;
              const entry = { type, value: v };
              if (extra && extra.role) entry.role = extra.role;
              if (extra && extra.anchor) entry.anchor = extra.anchor;
              if (extra && extra.unstable) entry.unstable = true;
              list.push(entry);
            };
            const TEST_HOOKS = ['data-testid','data-test-id','data-test','data-qa','data-cy'];
            for (const a of TEST_HOOKS) {
              const val = el.getAttribute(a);
              if (val) push(a, val, { unstable: isUnstableValue(val) });
            }
            if (el.id) push('id', el.id, { unstable: isUnstableValue(el.id) });
            if (el.getAttribute('name')) push('name', el.getAttribute('name'));
            if (el.getAttribute('for')) push('for', el.getAttribute('for'));
            for (const attr of Array.from(el.attributes || [])) {
              if (attr.name.startsWith('data-') && !TEST_HOOKS.includes(attr.name)) {
                push(attr.name, attr.value, { unstable: isUnstableValue(attr.value) });
              }
            }
            for (const attr of Array.from(el.attributes || [])) {
              if (!attr.name.startsWith('aria-')) continue;
              if (attr.name === 'aria-labelledby') {
                const texts = attr.value.split(/\s+/).map(id => {
                  const n = doc.getElementById(id);
                  return n ? (n.textContent || '').trim() : '';
                }).filter(Boolean);
                if (texts.length) push('aria-labelledby', texts.join(' '));
              } else {
                push(attr.name, attr.value);
              }
            }
            const role = el.getAttribute('role') || implicitRole(el);
            const accName = getLabelFor(el) || (el.innerText || el.textContent || '').trim();
            if (role && accName) push('role', accName, { role });
            if (el.getAttribute('title')) push('title', el.getAttribute('title'));
            if (el.getAttribute('alt')) push('alt', el.getAttribute('alt'));
            const labelText = getLabelFor(el);
            if (labelText) push('label', labelText);
            if (el.getAttribute('placeholder')) push('placeholder', el.getAttribute('placeholder'));
            const text = (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ');
            if (text && text.length <= 120) { push('exact-text', text); push('text', text); }
            // `value` intentionally not captured — mutable state, not a locator.
            if (el.id && !isUnstableValue(el.id)) push('css', `#${CSS.escape(el.id)}`);
            const cls = (el.className || '').toString().trim().split(/\s+/)
              .filter(Boolean).filter(c => !isUnstableValue(c));
            if (cls.length) push('css', `${tag}.${cls.slice(0, 3).map(c => CSS.escape(c)).join('.')}`);
            if (el.getAttribute('name')) push('css', `${tag}[name=${JSON.stringify(el.getAttribute('name'))}]`);
            const cp = cssPath(el);
            if (cp) push('css', cp);
            for (const ax of anchoredXPaths(el)) push('xpath', ax.value, { anchor: ax.anchor });
            const abs = absXPath(el);
            if (abs) push('xpath-absolute', abs);
            return list;
          };
          const STRATEGY_TIERS = {
            'data-testid': 100, 'data-test-id': 100, 'data-test': 100, 'data-qa': 100, 'data-cy': 100,
            'id': 90, 'role': 70,
            'aria-label': 65, 'aria-labelledby': 65, 'label': 65, 'for': 65,
            'name': 60, 'placeholder': 60, 'title': 60, 'alt': 60,
            'exact-text': 52, 'text': 50, 'xpath': 40, 'css': 30, 'xpath-absolute': 10,
          };
          const strategyTier = (type) => {
            if (type in STRATEGY_TIERS) return STRATEGY_TIERS[type];
            if (type.startsWith('data-')) return 80;
            if (type.startsWith('aria-')) return 45;
            return 20;
          };
          const rankStrategies = (rawList) => (rawList || [])
            .map((s, i) => ({ s, i, score: strategyTier(s.type) - (s.unstable ? 35 : 0) }))
            .sort((a, b) => (b.score - a.score) || (a.i - b.i))
            .map(x => x.s);

          // ---------- fields ----------
          const controls = Array.from(
            doc.querySelectorAll('input, select, textarea, [role="textbox"], [role="combobox"], [role="listbox"]')
          );

          const mandatory_fields = [];
          const readonly_fields = [];
          const display_fields = [];
          const dom_metadata = {};

          controls.slice(0, 500).forEach((el) => {
            const visible = isVisible(el);
            const labelText = getLabelFor(el);
            const key =
              normalizeKey(el.name || el.id || labelText || el.getAttribute('aria-label') || el.getAttribute('role') || 'field');

            const required =
              el.hasAttribute('required') ||
              el.getAttribute('aria-required') === 'true' ||
              /\*$/.test((labelText || '').trim());

            const readonly =
              el.hasAttribute('readonly') ||
              el.hasAttribute('disabled') ||
              el.getAttribute('aria-readonly') === 'true';

            const meta = {
              key,
              selector: cssPath(el),
              tag: (el.tagName || '').toLowerCase(),
              input_type: (el.getAttribute('type') || '').toLowerCase() || null,
              role: el.getAttribute('role') || null,
              label: labelText || null,
              normalized_label: norm(labelText),
              visible,
              hidden: !visible,
              required,
              readonly,
              pattern: el.getAttribute('pattern') || null,
              min: el.getAttribute('min') || null,
              max: el.getAttribute('max') || null,
              maxlength: el.getAttribute('maxlength') || null,
              field_type: inferFieldType(el),
              value: (el.value || '').toString().slice(0, 200) || null,
              strategies: rankStrategies(collectRawStrategies(el)),
              dynamic: false // set by consumer by diffing steps
            };

            dom_metadata[key] = meta;

            if (readonly) readonly_fields.push(meta);
            if (required) mandatory_fields.push(meta);
          });

          // display-only / computed values
          const displayNodes = Array.from(
            doc.querySelectorAll('span, p, h1, h2, h3, h4, h5, h6, label, td, th, [data-display], [role="status"]')
          ).filter((el) => {
            if (!isVisible(el)) return false;
            // Structural containers clone their descendants' text; preserve
            // only leaf/direct-text nodes with their actual screen labels.
            return el.childElementCount === 0 || (el.childNodes.length === 1 && el.childNodes[0].nodeType === Node.TEXT_NODE);
          });

          const seenDisplayText = new Set();
          displayNodes.slice(0, 150).forEach((n) => {
            const txt = (n.innerText || n.textContent || '').trim().replace(/\s+/g, ' ');
            if (!txt || txt.length < 2 || txt.length > 120) return;

            const normalizedText = txt.toLowerCase();
            if (seenDisplayText.has(normalizedText)) return;
            seenDisplayText.add(normalizedText);

            const key = normalizeKey(n.getAttribute('data-testid') || n.id || txt.slice(0, 30));
            display_fields.push({ key, selector: cssPath(n), text: txt });
          });

          // ---------- popups/messages ----------
          const popups = [];
          const inline_errors = [];
          const messages = [];

          const addMessage = (type, severity, node, text, source = 'learn') => {
            if (!text) return;
            const entry = {
              selector: cssPath(node),
              type,                 // modal / toast / banner / inline_error / validation / success
              severity,             // error / warning / confirmation / validation / info / success
              messageText: text.slice(0, 250),
              source
            };
            messages.push(entry);
            if (type === 'modal' || type === 'toast' || type === 'banner') popups.push(entry);
            if (type === 'inline_error' || type === 'validation') inline_errors.push(entry);
          };

          // modals/dialogs
          const dialogNodes = doc.querySelectorAll(
            '[role="dialog"], [role="alertdialog"], .modal.show, .modal[aria-hidden="false"], [aria-modal="true"]'
          );
          dialogNodes.forEach((d) => {
            const text = (d.textContent || '').trim();
            if (text) addMessage('modal', 'confirmation', d, text);
          });

          // toasts & alerts
          const toastNodes = doc.querySelectorAll(
            '[role="alert"], .toast.show, .toast:not(.hide), .notification, .snackbar'
          );
          toastNodes.forEach((t) => {
            const text = (t.textContent || '').trim();
            if (text) addMessage('toast', 'info', t, text);
          });

          // inline errors
          const errorNodes = doc.querySelectorAll(
            '.error, .invalid-feedback, .field-error, .has-error, [aria-invalid="true"]'
          );
          errorNodes.forEach((e) => {
            const text = (e.textContent || '').trim();
            if (text) addMessage('inline_error', 'validation', e, text);
          });

          // banners
          const bannerNodes = doc.querySelectorAll(
            '.banner-error, .banner-warning, .alert-danger, .alert-warning, .alert-success'
          );
          bannerNodes.forEach((b) => {
            const text = (b.textContent || '').trim();
            if (!text) return;
            let sev = 'info';
            const cls = (b.className || '').toString().toLowerCase();
            if (cls.includes('error') || cls.includes('danger')) sev = 'error';
            else if (cls.includes('warning')) sev = 'warning';
            else if (cls.includes('success')) sev = 'success';
            addMessage('banner', sev, b, text);
          });

          return {
            snapshotStep: ev && typeof ev.step === 'number' ? ev.step : null,
            url,
            reason: ev && ev.reason,
            label: ev && ev.label,
            documentTitle: title,
            locationPathname: pathname,

            dom_metadata,
            display_fields,
            readonly_fields,
            mandatory_fields,
            popups,
            inline_errors,
            messages
          };
        }, event);

        const keyframeId = `kf_${String(keyframes.length + 1).padStart(3, '0')}`;
        currentKeyframeId = keyframeId;
        lastKnownPathname = frame.pathname;
        lastKnownRoute = frame.routeKey || frame.pathname;
        lastDomHash = frame.domHash;
        keyframes.push({
          keyframe_id: keyframeId,
          trigger_step: step,
          url: event.url,
          pathname: snapshot.locationPathname || frame.pathname,
          document_title: snapshot.documentTitle || '',
          reason,
          catalog: snapshot.dom_metadata || {},
          display_fields: snapshot.display_fields || [],
          readonly_fields: snapshot.readonly_fields || [],
          mandatory_fields: snapshot.mandatory_fields || [],
          popups: snapshot.popups || [],
          inline_errors: snapshot.inline_errors || [],
          messages: snapshot.messages || []
        });
        event.keyframe_ref = keyframeId;
        event.transition_to_keyframe = keyframeId;
        event.target = frame.target || frame.activeElement || null;
      } catch (e) {
        // Best-effort only; do not block recorder on DOM snapshot errors.
        console.warn('[warn] DOM snapshot failed:', e.message || e);
      }

      step += 1;
      snapIndex += 1;
      console.log(`[snap] ${reason} -> ${path.relative(process.cwd(), filePath)}`);
    } catch (e) {
      console.warn('[warn] Failed to take screenshot:', e.message || e);
    }
  }

  // ========== CLIENT-SIDE SCRIPT (shared across all pages) ==========
  // This is the script injected into each page for event capture
  const clientSideScript = () => {
    function safeCall(fn) { try { fn(); } catch { /* ignore */ } }

    function debounce(fn, delay) {
      let t;
      return (...args) => {
        clearTimeout(t);
        t = setTimeout(() => safeCall(() => fn(...args)), delay);
      };
    }

    // basic CSS path generator for marks
    function cssPath(el) {
      try {
        if (!el || !(el instanceof Element)) return null;
        const parts = [];
        let node = el;
        while (node && node.nodeType === 1 && parts.length < 6) {
          let part = node.nodeName.toLowerCase();
          if (node.id) {
            part += `#${node.id}`;
            parts.unshift(part);
            break;
          } else {
            const cls = (node.className || '').toString().trim().split(/\s+/).filter(Boolean);
            if (cls.length) part += `.${cls.slice(0, 2).join('.')}`;
            const parent = node.parentElement;
            if (parent) {
              const siblings = Array.from(parent.children).filter(c => c.nodeName === node.nodeName);
              if (siblings.length > 1) {
                const idx = siblings.indexOf(node) + 1;
                part += `:nth-of-type(${idx})`;
              }
            }
          }
          parts.unshift(part);
          node = node.parentElement;
        }
        return parts.join(' > ');
      } catch {
        return null;
      }
    }

    function getLabel(el) {
      if (!el) return '';
      const aria = el.getAttribute('aria-label');
      if (aria) return aria;
      if (el.id) {
        const lbl = document.querySelector(`label[for="${CSS.escape(el.id)}"]`);
        if (lbl) return (lbl.textContent || '').trim();
      }
      const closestLabel = el.closest('label');
      if (closestLabel) return (closestLabel.textContent || '').trim();
      return (el.getAttribute('placeholder') || el.innerText || el.textContent || '').trim();
    }

    // ===== Locator strategy capture (exhaustive + priority-ranked) =====
    // Framework-generated values (MUI/React/emotion) are captured but flagged
    // `unstable` so ranking demotes them rather than losing the information.
    function isUnstableValue(v) {
      if (!v) return true;
      const s = String(v).trim();
      if (!s) return true;
      if (/^:r[0-9a-z]+:$/i.test(s)) return true;        // React useId  :r1:
      if (/^mui-\d+$/i.test(s)) return true;             // MUI auto id
      if (/^(css|emotion|sc)-[a-z0-9]{4,}$/i.test(s)) return true; // emotion/styled
      if (/^[a-f0-9]{8,}$/i.test(s)) return true;        // long hex hashes
      if (/^[a-z0-9]{1,3}-[a-z0-9]{6,}$/i.test(s)) return true;    // generic hashed
      return false;
    }

    function implicitRole(el) {
      const tag = el.tagName.toLowerCase();
      const type = (el.getAttribute('type') || '').toLowerCase();
      if (tag === 'button') return 'button';
      if (tag === 'a' && el.hasAttribute('href')) return 'link';
      if (tag === 'select') return 'combobox';
      if (tag === 'textarea') return 'textbox';
      if (tag === 'img') return 'img';
      if (/^h[1-6]$/.test(tag)) return 'heading';
      if (tag === 'input') {
        if (type === 'submit' || type === 'button' || type === 'reset') return 'button';
        if (type === 'checkbox') return 'checkbox';
        if (type === 'radio') return 'radio';
        if (type === 'range') return 'slider';
        if (['text', 'email', 'tel', 'url', 'search', 'password', 'number', ''].includes(type)) return 'textbox';
      }
      return '';
    }

    function accessibleNameFor(el) {
      const aria = el.getAttribute('aria-label');
      if (aria && aria.trim()) return aria.trim();
      const labelledBy = el.getAttribute('aria-labelledby');
      if (labelledBy) {
        const texts = labelledBy.split(/\s+/).map(id => {
          const n = document.getElementById(id);
          return n ? (n.textContent || '').trim() : '';
        }).filter(Boolean);
        if (texts.length) return texts.join(' ');
      }
      const lbl = getLabel(el);
      if (lbl) return lbl;
      return (el.innerText || el.textContent || '').trim();
    }

    // Absolute /html/tag[n]/... path — unique but brittle, last-resort only.
    function absXPath(el) {
      try {
        if (!el || el.nodeType !== 1) return null;
        const parts = [];
        let node = el;
        while (node && node.nodeType === 1 && node !== document.documentElement) {
          const tag = node.nodeName.toLowerCase();
          let idx = 1;
          let sib = node.previousElementSibling;
          while (sib) {
            if (sib.nodeName === node.nodeName) idx++;
            sib = sib.previousElementSibling;
          }
          parts.unshift(`${tag}[${idx}]`);
          node = node.parentElement;
        }
        return '/html/' + parts.join('/');
      } catch {
        return null;
      }
    }

    // Anchored relative xpaths: //*[@id="anchor"]/relative/tail — far less brittle
    // than the absolute path because only the tail below the anchor must hold.
    function anchoredXPaths(el) {
      const found = [];
      try {
        const tail = [];
        let node = el;
        while (node && node.nodeType === 1 && node !== document.documentElement) {
          const tag = node.nodeName.toLowerCase();
          let idx = 1;
          let sib = node.previousElementSibling;
          while (sib) {
            if (sib.nodeName === node.nodeName) idx++;
            sib = sib.previousElementSibling;
          }
          if (node !== el) {
            const atid = node.getAttribute('data-testid') || node.getAttribute('data-test-id');
            const aid = node.getAttribute('id');
            if (atid && !isUnstableValue(atid)) {
              found.push({ attr: 'data-testid', val: atid, tail: tail.slice() });
            } else if (aid && !isUnstableValue(aid)) {
              found.push({ attr: 'id', val: aid, tail: tail.slice() });
            }
          }
          tail.unshift(`${tag}[${idx}]`);
          node = node.parentElement;
        }
      } catch { /* ignore */ }
      return found.slice(0, 2).map(a => ({
        value: `//*[@${a.attr}=${JSON.stringify(a.val)}]` + (a.tail.length ? '/' + a.tail.join('/') : ''),
        anchor: a.val,
      }));
    }

    // Capture every locator candidate derivable from the element (unranked).
    function collectRawStrategies(el) {
      const list = [];
      if (!el || el.nodeType !== 1) return list;
      const tag = el.tagName.toLowerCase();
      const push = (type, value, extra) => {
        if (value === null || value === undefined) return;
        const v = String(value).trim();
        if (!v) return;
        const entry = { type, value: v };
        if (extra && extra.role) entry.role = extra.role;
        if (extra && extra.anchor) entry.anchor = extra.anchor;
        if (extra && extra.unstable) entry.unstable = true;
        list.push(entry);
      };
      const TEST_HOOKS = ['data-testid', 'data-test-id', 'data-test', 'data-qa', 'data-cy'];

      // test hooks
      for (const a of TEST_HOOKS) {
        const val = el.getAttribute(a);
        if (val) push(a, val, { unstable: isUnstableValue(val) });
      }
      // identity
      if (el.id) push('id', el.id, { unstable: isUnstableValue(el.id) });
      if (el.getAttribute('name')) push('name', el.getAttribute('name'));
      if (el.getAttribute('for')) push('for', el.getAttribute('for'));
      // every other data-* attribute (open-ended)
      for (const attr of Array.from(el.attributes || [])) {
        if (attr.name.startsWith('data-') && !TEST_HOOKS.includes(attr.name)) {
          push(attr.name, attr.value, { unstable: isUnstableValue(attr.value) });
        }
      }
      // every aria-* attribute
      for (const attr of Array.from(el.attributes || [])) {
        if (!attr.name.startsWith('aria-')) continue;
        if (attr.name === 'aria-labelledby') {
          const texts = attr.value.split(/\s+/).map(id => {
            const n = document.getElementById(id);
            return n ? (n.textContent || '').trim() : '';
          }).filter(Boolean);
          if (texts.length) push('aria-labelledby', texts.join(' '));
        } else {
          push(attr.name, attr.value);
        }
      }
      // role + accessible name
      const role = el.getAttribute('role') || implicitRole(el);
      const accName = accessibleNameFor(el);
      if (role && accName) push('role', accName, { role });
      // title / alt
      if (el.getAttribute('title')) push('title', el.getAttribute('title'));
      if (el.getAttribute('alt')) push('alt', el.getAttribute('alt'));
      // label / placeholder
      const labelText = getLabel(el);
      if (labelText) push('label', labelText);
      if (el.getAttribute('placeholder')) push('placeholder', el.getAttribute('placeholder'));
      // text content
      const text = (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ');
      if (text && text.length <= 120) {
        push('exact-text', text);
        push('text', text);
      }
      // NOTE: element `value` is intentionally NOT captured — it is mutable
      // element state, not a way to locate the element, and per-keystroke
      // input events would otherwise flood the list with partial values.
      // css selectors
      if (el.id && !isUnstableValue(el.id)) push('css', `#${CSS.escape(el.id)}`);
      const cls = (el.className || '').toString().trim().split(/\s+/)
        .filter(Boolean).filter(c => !isUnstableValue(c));
      if (cls.length) push('css', `${tag}.${cls.slice(0, 3).map(c => CSS.escape(c)).join('.')}`);
      if (el.getAttribute('name')) push('css', `${tag}[name=${JSON.stringify(el.getAttribute('name'))}]`);
      const cp = cssPath(el);
      if (cp) push('css', cp);
      // xpath
      for (const ax of anchoredXPaths(el)) push('xpath', ax.value, { anchor: ax.anchor });
      const abs = absXPath(el);
      if (abs) push('xpath-absolute', abs);

      return list;
    }

    // Fixed priority tiers — higher score is tried first by BasePage's retry loop.
    const STRATEGY_TIERS = {
      'data-testid': 100, 'data-test-id': 100, 'data-test': 100, 'data-qa': 100, 'data-cy': 100,
      'id': 90,
      'role': 70,
      'aria-label': 65, 'aria-labelledby': 65, 'label': 65, 'for': 65,
      'name': 60, 'placeholder': 60, 'title': 60, 'alt': 60,
      'exact-text': 52, 'text': 50,
      'xpath': 40,
      'css': 30,
      'value': 25,
      'xpath-absolute': 10,
    };
    function strategyTier(type) {
      if (type in STRATEGY_TIERS) return STRATEGY_TIERS[type];
      if (type.startsWith('data-')) return 80;   // other data-* attributes
      if (type.startsWith('aria-')) return 45;   // other aria-* attributes
      return 20;
    }
    // Sort exhaustive list into priority order; `unstable` entries demoted 35pts.
    function rankStrategies(rawList) {
      return (rawList || [])
        .map((s, i) => ({ s, i, score: strategyTier(s.type) - (s.unstable ? 35 : 0) }))
        .sort((a, b) => (b.score - a.score) || (a.i - b.i))
        .map(x => x.s);
    }
    function captureStrategies(el) {
      return rankStrategies(collectRawStrategies(el));
    }

    // Text entry creates one DOM `input` event per keystroke.  Preserve the
    // terminal value and locator payload, but defer emission until typing
    // settles so a field produces one meaningful Learn event and screenshot.
    const inputBuffer = new Map();
    const isTextEntryElement = (el) => {
      if (el instanceof HTMLTextAreaElement) return true;
      if (!(el instanceof HTMLInputElement)) return false;
      return new Set(['', 'text', 'password', 'number', 'email', 'search', 'tel', 'url']).has((el.type || '').toLowerCase());
    };
    const flushInputBuffer = (targetEl) => {
      if (!targetEl || !inputBuffer.has(targetEl)) return;
      const item = inputBuffer.get(targetEl);
      clearTimeout(item.timer);
      inputBuffer.delete(targetEl);
      safeCall(() => window.recordInput({
        name: item.name,
        value: (targetEl.value || '').toString().slice(0, 100),
        isCheckbox: false,
        isRadio: false,
        isAutoSuggest: item.isAutoSuggest,
        selector: item.selector,
        strategies: item.strategies
      }));
    };
    const flushAllInputs = () => {
      for (const el of Array.from(inputBuffer.keys())) flushInputBuffer(el);
    };
    const bufferTextInput = (el, payload) => {
      const existing = inputBuffer.get(el);
      if (existing) clearTimeout(existing.timer);
      inputBuffer.set(el, {
        ...payload,
        timer: setTimeout(() => flushInputBuffer(el), 350)
      });
    };

    // ----- Floating Learn panel -----
    const panel = document.createElement('div');
    panel.id = '__learn_panel__';
    panel.style.cssText = `
      position: fixed; right: 12px; bottom: 12px; z-index: 2147483647;
      background: rgba(20,20,20,0.9); color: #fff; font: 12px sans-serif;
      padding: 8px 10px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.4);
      display:flex; gap:8px; align-items:center;
    `;
    panel.innerHTML = `
      <span style="font-weight:600;">Learn Mode</span>
      <button id="__learn_toggle_mark__" style="cursor:pointer;border:0;border-radius:6px;padding:4px 8px;">Marking: OFF</button>
      <span style="opacity:0.8;">(Shift+Click / DblClick / RightClick)</span>
    `;
    document.addEventListener('DOMContentLoaded', () => document.body.appendChild(panel));
    let markingMode = false;
    const toggleBtn = () => {
      const b = document.getElementById('__learn_toggle_mark__');
      if (!b) return;
      b.textContent = `Marking: ${markingMode ? 'ON' : 'OFF'}`;
      b.style.background = markingMode ? '#0a7' : '#444';
      b.style.color = '#fff';
    };
    document.addEventListener('click', (e) => {
      if (e.target && e.target.id === '__learn_toggle_mark__') {
        e.preventDefault(); e.stopPropagation();
        markingMode = !markingMode;
        toggleBtn();
      }
    }, true);

    // ----- Context menu for marking -----
    let menu;
    function closeMenu() {
      if (menu && menu.parentNode) menu.parentNode.removeChild(menu);
      menu = null;
    }

    function openMenu(x, y, el) {
      closeMenu();
      menu = document.createElement('div');
      menu.id = '__learn_ctx_menu__';
      menu.style.cssText = `
        position: fixed; left:${x}px; top:${y}px; z-index:2147483647;
        background:#1e1e1e; color:#fff; border:1px solid #333;
        border-radius:8px; padding:6px; font:12px sans-serif; min-width:160px;
      `;
      const items = [
        { label: 'Mark for verification', kind: 'verification' },
        { label: 'Mark mandatory', kind: 'mandatory' },
        { label: 'Mark popup', kind: 'popup' },
        { label: 'Mark error', kind: 'error' },
        { label: 'Mark business rule', kind: 'business_rule' },
        { label: 'Mark navigation', kind: 'navigation' },
      ];
      items.forEach(it => {
        const row = document.createElement('div');
        row.textContent = it.label;
        row.style.cssText = 'padding:6px 8px; cursor:pointer; border-radius:6px;';
        row.addEventListener('mouseenter', () => row.style.background = '#333');
        row.addEventListener('mouseleave', () => row.style.background = 'transparent');
        row.addEventListener('click', () => {
          const payload = {
            kind: it.kind === 'error' ? 'verification' : it.kind,
            selector: cssPath(el),
            label: getLabel(el),
            value: (el && 'value' in el ? el.value : (el.textContent || el.innerText || '')).toString().slice(0, 200),
            url: window.location.href,
            step: window.__learn_step__ || null
          };
          safeCall(() => window.recordHumanMark(payload));
          closeMenu();
        });
        menu.appendChild(row);
      });
      document.body.appendChild(menu);
    }

    document.addEventListener('click', () => closeMenu(), true);
    document.addEventListener('scroll', () => closeMenu(), true);

    document.addEventListener('contextmenu', (event) => {
      const target = event.target;
      if (!target || !(target instanceof HTMLElement)) return;
      event.preventDefault();
      openMenu(event.clientX, event.clientY, target);
    }, true);

    // ----- Existing CTA / submit / input capture -----
    window.addEventListener('click', event => {
      // A click can submit or navigate before the debounce fires.
      flushAllInputs();
      const target = event.target;
      if (!target || !(target instanceof HTMLElement)) return;
      const tag = target.tagName.toLowerCase();
      const type = (target.getAttribute('type') || '').toLowerCase();
      const role = target.getAttribute('role') || '';
      const ariaLabel = target.getAttribute('aria-label') || '';
      const dataTestId = target.getAttribute('data-testid') || target.getAttribute('data-test-id') || '';
      const text = (target.innerText || target.value || ariaLabel || '').trim();
      // Capture href for anchor tags (links) - walk up to find nearest anchor if clicked on child
      let href = '';
      if (tag === 'a') {
        href = target.getAttribute('href') || '';
      } else {
        const anchor = target.closest('a');
        if (anchor) href = anchor.getAttribute('href') || '';
      }
      
      // Check if click is on or inside a button element
      const parentButton = target.closest('button');
      const isClickOnButton = tag === 'button' || parentButton !== null;
      
      // Check if this is a navigation link (anchor with href that navigates)
      const parentAnchor = tag === 'a' ? target : target.closest('a');
      const anchorHref = parentAnchor ? parentAnchor.getAttribute('href') : '';
      const isNavigationLink = parentAnchor && anchorHref && anchorHref !== '#' && !anchorHref.startsWith('javascript:');
      
      // Check for MUI Accordion clicks (accordion header that expands/collapses content)
      // Also capture MUI Card headers that are clickable to expand/collapse
      const accordionSummary = target.closest('.MuiAccordionSummary-root') || 
                               target.closest('[role="button"][aria-expanded]') ||
                               target.closest('.MuiCardHeader-root');  // MUI Card headers are often clickable
      const isAccordionClick = accordionSummary !== null;

      // Check if click is inside a modal/popup/dialog container
      const modalAncestor = target.closest(
        '[role="dialog"], [role="alertdialog"], [aria-modal="true"], ' +
        '.modal.show, .modal[aria-hidden="false"], .modal-dialog, ' +
        '.popup-static, .custom_modal, ' +
        '.cdk-overlay-container, .mat-dialog-container, ' +
        '.MuiDialog-root, .MuiModal-root, ' +
        '.ant-modal-wrap, .p-dialog'
      );
      const isInsideModal = modalAncestor !== null;

      // Expanded button detection - includes anchors, divs styled as buttons, dropdown options, accordions
      const isButton =
        tag === 'button' ||
        parentButton !== null ||  // Clicked inside a button (SVG icon, etc.)
        (tag === 'input' && (type === 'submit' || type === 'button')) ||
        role === 'button' ||
        role === 'menuitem' ||
        role === 'option' ||
        role === 'tab' ||
        isNavigationLink ||  // Capture all navigation links
        isAccordionClick ||  // Capture MUI Accordion expand/collapse clicks
        (tag === 'a' && (target.classList.contains('btn') || target.classList.contains('button') || target.getAttribute('href') === '#' || !target.getAttribute('href'))) ||
        (tag === 'div' && (role === 'button' || target.classList.contains('btn') || target.classList.contains('button') || target.getAttribute('tabindex') === '0'));
      
      // Check for menu items FIRST (MUI MenuItem, etc.) - before dropdown option check
      // This prevents menu items from being incorrectly flagged as dropdown options
      const menuItemElement = target.closest('[role="menuitem"]') || target.closest('.MuiMenuItem-root');
      const isMenuItem = 
        role === 'menuitem' ||
        target.classList.contains('MuiMenuItem-root') ||
        menuItemElement !== null;

      // Also capture clicks on dropdown option elements (custom dropdowns like React-Select, MUI, etc.)
      // But NOT if it's already identified as a menu item
      // Also captures auto-suggest/typeahead suggestion list item clicks
      const isDropdownOption =
        !isMenuItem && (  // Don't flag as dropdown if it's a menu item
          role === 'option' ||
          role === 'listbox' ||
          target.classList.contains('option') ||
          target.classList.contains('dropdown-item') ||
          target.classList.contains('select-option') ||
          target.closest('[role="listbox"]') ||
          target.closest('.dropdown-menu') ||
          target.closest('.select-menu') ||
          // Auto-suggest / typeahead suggestion list patterns
          target.closest('[class*="autocomplete"]') ||
          target.closest('[class*="typeahead"]') ||
          target.closest('[class*="autosuggest"]') ||
          target.closest('[class*="suggestion"]') ||
          target.closest('[class*="combobox-list"]') ||
          target.closest('[aria-label*="suggestion"]') ||
          target.closest('ul[id*="typeahead"]') ||
          target.closest('ul[id*="autocomplete"]') ||
          // Angular-specific auto-suggest patterns
          target.closest('[class*="ng-option"]') ||
          target.closest('ng-dropdown-panel') ||
          // Common auto-complete list containers
          (target.closest('ul, ol') && target.closest('ul, ol').previousElementSibling &&
           target.closest('ul, ol').previousElementSibling.matches &&
           target.closest('ul, ol').previousElementSibling.matches('input[aria-autocomplete], input[role="combobox"], input[aria-owns], input[aria-controls]'))
        );
      // Note: Removed 'menu-item' class check and '[role="menu"]' check from dropdown detection
      // because these overlap with actual menu items (role="menuitem")

      // Human marking via Shift+Click or marking mode
      if (markingMode || event.shiftKey) {
        const payload = {
          kind: 'verification',
          selector: cssPath(target),
          label: getLabel(target) || text,
          value: (target.value || text || '').toString().slice(0, 200),
          url: window.location.href,
          step: window.__learn_step__ || null
        };
        safeCall(() => window.recordHumanMark(payload));
        return; // avoid double-recording as CTA click
      }

      // Record dropdown option selections (including auto-suggest items)
      if (isDropdownOption && text) {
        // Try to identify the associated input field (for auto-suggest)
        let associatedInput = '';
        const listContainer = target.closest('[role="listbox"], ul, ol, [class*="suggestion"], [class*="autocomplete"], [class*="typeahead"]');
        if (listContainer) {
          // Check if there's an input that owns/controls this list
          const listId = listContainer.id;
          if (listId) {
            const owningInput = document.querySelector(`input[aria-owns="${listId}"], input[aria-controls="${listId}"], input[list="${listId}"]`);
            if (owningInput) {
              associatedInput = owningInput.name || owningInput.id || owningInput.getAttribute('placeholder') || '';
            }
          }
          // Fallback: look for a nearby focused or recently-used input
          if (!associatedInput) {
            const nearbyInput = listContainer.previousElementSibling;
            if (nearbyInput && nearbyInput.matches('input')) {
              associatedInput = nearbyInput.name || nearbyInput.id || nearbyInput.getAttribute('placeholder') || '';
            }
          }
          // Fallback: find focused input on page
          if (!associatedInput) {
            const focusedInput = document.activeElement;
            if (focusedInput && focusedInput.matches('input')) {
              associatedInput = focusedInput.name || focusedInput.id || focusedInput.getAttribute('placeholder') || '';
            }
          }
        }
        window.recordClick({ tag, type, role, text: text.slice(0, 80), isDropdownOption: true, isAutoSuggestOption: !!associatedInput, associatedInput: associatedInput, selector: cssPath(target), href, strategies: captureStrategies(target) });
        return;
      }

      // Record menu item clicks (MUI MenuItem, etc.) - already checked earlier
      if (isMenuItem && text) {
        // Use the menu item element's selector for better targeting, not the inner element
        const menuEl = menuItemElement || target;
        const menuSelector = cssPath(menuEl);
        window.recordClick({ tag: menuItemElement ? menuItemElement.tagName.toLowerCase() : tag, type, role: 'menuitem', text: text.slice(0, 80), isMenuItem: true, selector: menuSelector, href, strategies: captureStrategies(menuEl) });
        return;
      }

      // Record MUI Accordion expand/collapse clicks
      if (isAccordionClick) {
        const ariaExpanded = accordionSummary.getAttribute('aria-expanded');
        const accordionText = (accordionSummary.innerText || accordionSummary.textContent || accordionSummary.getAttribute('aria-label') || '').trim().split('\n')[0].slice(0, 80);
        const accordionSelector = cssPath(accordionSummary);
        window.recordClick({
          tag: 'div',
          type,
          role: 'button',
          text: accordionText || 'accordion',
          selector: accordionSelector,
          href: '',
          isAccordion: true,
          ariaExpanded: ariaExpanded,
          strategies: captureStrategies(accordionSummary)
        });
        return;
      }

      // Record clicks on interactive elements inside modals/popups
      // (elements that don't match standard button patterns but are clearly clickable)
      const isModalInteractive = isInsideModal && !isButton && (
        window.getComputedStyle(target).cursor === 'pointer' ||
        window.getComputedStyle(target.parentElement || target).cursor === 'pointer' ||
        /\b(counter|card|item|tile|option|action|select|choice)\b/i.test(target.className) ||
        /\b(counter|card|item|tile|option|action|select|choice)\b/i.test((target.parentElement || target).className)
      );

      if (isModalInteractive) {
        let modalTarget = target;
        const container = target.closest('.counter, .counter-item, .card, .tile, [data-value], [data-id]')
          || target.closest('[style*="cursor: pointer"], [style*="cursor:pointer"]');
        if (container && modalAncestor.contains(container)) {
          modalTarget = container;
        }
        const modalText = (modalTarget.innerText || modalTarget.textContent || modalTarget.getAttribute('aria-label') || '').trim().split('\n')[0].slice(0, 80);
        if (modalText) {
          window.recordClick({
            tag: modalTarget.tagName.toLowerCase(),
            type,
            role: role || '',
            text: modalText,
            selector: cssPath(modalTarget),
            href: '',
            isModalAction: true,
            strategies: captureStrategies(modalTarget)
          });
          return;
        }
      }

      // Record navigation link clicks (anchor tags with real hrefs)
      if (isNavigationLink) {
        const linkText = (parentAnchor.innerText || parentAnchor.textContent || parentAnchor.getAttribute('aria-label') || '').trim().split('\n')[0].slice(0, 80);
        const linkSelector = cssPath(parentAnchor);
        // If the link has meaningful text, use it; otherwise use the href path for identification
        const effectiveLinkText = linkText || anchorHref.split('/').pop() || 'link';
        window.recordClick({
          tag: 'a',
          type,
          role,
          text: effectiveLinkText,
          selector: linkSelector,
          href: anchorHref,
          isNavigationLink: true,
          strategies: captureStrategies(parentAnchor)
        });
        return;
      }

      // For buttons without text (like avatar/icon buttons), try to get identifier from id, aria-label, or parent
      let buttonId = target.id || target.getAttribute('aria-label') || '';
      let buttonSelector = cssPath(target);
      
      // If we clicked inside a button (e.g., on SVG icon), use the button's attributes and selector
      if (parentButton) {
        buttonId = buttonId || parentButton.id || parentButton.getAttribute('aria-label') || parentButton.getAttribute('data-test-id') || parentButton.getAttribute('title') || '';
        // Use the button's CSS path, not the inner element's path
        buttonSelector = cssPath(parentButton);
      }
      
      // FALLBACK: Always record clicks on buttons with aria-haspopup (menu triggers) even if isButton is false
      // This catches edge cases where the button detection might fail
      if (parentButton && parentButton.hasAttribute('aria-haspopup')) {
        const menuBtnId = parentButton.id || parentButton.getAttribute('aria-label') || parentButton.getAttribute('data-test-id') || parentButton.getAttribute('title') || 'menu-button';
        const menuBtnSelector = cssPath(parentButton);
        window.recordClick({
          tag: 'button',
          type,
          role: 'button',
          text: menuBtnId,
          selector: menuBtnSelector,
          href: '',
          isIconButton: true,
          buttonId: menuBtnId,
          strategies: captureStrategies(parentButton)
        });
        return;
      }
      
      // Record button clicks - allow buttons with either text OR an id/aria-label
      if (!isButton || (!text && !buttonId)) return;
      
      // Get the actual button text - if we clicked inside a button, get text from the button element
      let buttonText = text;
      if (parentButton && !buttonText) {
        buttonText = (parentButton.innerText || parentButton.textContent || '').trim().split('\n')[0];
      }
      // If still no text, try aria-label
      if (!buttonText && parentButton) {
        buttonText = parentButton.getAttribute('aria-label') || '';
      }
      
      const effectiveText = buttonText || buttonId;
      window.recordClick({ tag: parentButton ? 'button' : tag, type, role, text: effectiveText.slice(0, 80), selector: buttonSelector, href, buttonId, strategies: captureStrategies(parentButton || target) });
    }, true);

    // Double-click marks value verification
    window.addEventListener('dblclick', event => {
      const target = event.target;
      if (!target || !(target instanceof HTMLElement)) return;
      const text = (target.innerText || target.value || '').trim();
      const payload = {
        kind: 'verification',
        selector: cssPath(target),
        label: getLabel(target) || text,
        value: (target.value || text || '').toString().slice(0, 200),
        url: window.location.href,
        step: window.__learn_step__ || null
      };
      safeCall(() => window.recordHumanMark(payload));
    }, true);

    // Track the last clicked element for form submit attribution
    let lastClickedElement = null;
    let lastClickedInfo = null;
    
    // Capture ALL clicks to track the button that triggers form submit
    document.addEventListener('click', event => {
      const target = event.target;
      if (!target || !(target instanceof HTMLElement)) return;
      
      // Check if this is a submit button or could trigger form submission
      const tag = target.tagName.toLowerCase();
      const type = (target.getAttribute('type') || '').toLowerCase();
      const role = target.getAttribute('role') || '';
      const text = (target.innerText || target.textContent || '').trim().split('\n')[0].slice(0, 80);
      
      // Store info about potential submit button clicks
      if (tag === 'button' || (tag === 'input' && (type === 'submit' || type === 'button'))) {
        lastClickedElement = target;
        lastClickedInfo = {
          tag,
          type,
          role,
          text,
          selector: cssPath(target),
          strategies: captureStrategies(target),
          timestamp: Date.now()
        };
      }
    }, true);
    
    document.addEventListener('submit', event => {
      flushAllInputs();
      const form = event.target;
      if (!(form instanceof HTMLFormElement)) return;
      const name = form.getAttribute('name') || form.id || '';
      
      // Try to identify the submit button that triggered this
      let submitButton = null;
      
      // Check if we have a recently clicked element (within 100ms)
      if (lastClickedInfo && (Date.now() - lastClickedInfo.timestamp) < 100) {
        submitButton = lastClickedInfo;
      } else {
        // Try to find the submit button in the form
        const submitBtn = form.querySelector('button[type="submit"], input[type="submit"], button:not([type])');
        if (submitBtn) {
          const btnText = (submitBtn.innerText || submitBtn.textContent || submitBtn.value || '').trim().split('\n')[0].slice(0, 80);
          submitButton = {
            tag: submitBtn.tagName.toLowerCase(),
            type: submitBtn.getAttribute('type') || '',
            role: submitBtn.getAttribute('role') || '',
            text: btnText,
            selector: cssPath(submitBtn),
            strategies: captureStrategies(submitBtn)
          };
        }
      }
      
      window.recordFormSubmit({ 
        formName: name,
        submitButton: submitButton
      });
    }, true);

    document.addEventListener('input', event => {
      const el = event.target;
      if (!el || !(el instanceof HTMLInputElement || el instanceof HTMLTextAreaElement)) return;
      
      const inputType = (el.getAttribute('type') || '').toLowerCase();
      const isCheckbox = inputType === 'checkbox' || el.getAttribute('role') === 'checkbox';
      const isRadio = inputType === 'radio' || el.getAttribute('role') === 'radio';
      
      // For radio buttons, record as a distinct radio event (not a generic input/fill)
      if (isRadio) {
        let name = el.name || el.id || '';
        let selectedLabel = '';
        // Try to find label text for MUI radio buttons
        const muiLabel = el.closest('.MuiFormControlLabel-root');
        if (muiLabel) {
          const labelText = muiLabel.querySelector('.MuiFormControlLabel-label, .MuiTypography-root');
          if (labelText) {
            selectedLabel = (labelText.textContent || '').trim();
          }
        }
        // Try aria-label or aria-labelledby
        if (!selectedLabel) {
          selectedLabel = el.getAttribute('aria-label') || '';
        }
        if (!selectedLabel) {
          const labelledBy = el.getAttribute('aria-labelledby');
          if (labelledBy) {
            const labelEl = document.getElementById(labelledBy);
            if (labelEl) selectedLabel = (labelEl.textContent || '').trim();
          }
        }
        // Fallback: look for closest label
        if (!selectedLabel) {
          const closestLabel = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
          if (closestLabel) {
            selectedLabel = (closestLabel.textContent || '').trim();
          }
        }
        // Fallback to value attribute
        if (!selectedLabel) {
          selectedLabel = el.value || '';
        }
        // Try to find the radio group label (fieldset legend or MUI FormLabel)
        let groupLabel = '';
        const fieldset = el.closest('fieldset');
        if (fieldset) {
          const legend = fieldset.querySelector('legend');
          if (legend) groupLabel = (legend.textContent || '').trim();
        }
        if (!groupLabel) {
          const radioGroup = el.closest('[role="radiogroup"]');
          if (radioGroup) {
            const grpLabel = radioGroup.getAttribute('aria-label') || '';
            if (grpLabel) groupLabel = grpLabel;
            if (!groupLabel) {
              const labelledBy = radioGroup.getAttribute('aria-labelledby');
              if (labelledBy) {
                const labelEl = document.getElementById(labelledBy);
                if (labelEl) groupLabel = (labelEl.textContent || '').trim();
              }
            }
          }
        }
        if (!groupLabel) {
          const muiFormControl = el.closest('.MuiFormControl-root');
          if (muiFormControl) {
            const formLabel = muiFormControl.querySelector('.MuiFormLabel-root');
            if (formLabel) groupLabel = (formLabel.textContent || '').trim();
          }
        }
        if (!name && !selectedLabel) return;
        const radioName = groupLabel || name || 'radio';
        window.recordInput({ name: radioName.replace(/\s+/g, '_').slice(0, 50), value: selectedLabel.slice(0, 80), isRadio: true, groupLabel: groupLabel, selectedLabel: selectedLabel, selector: cssPath(el), strategies: captureStrategies(el) });
        return;
      }
      
      // For checkboxes, try to find a meaningful name/label
      let name = el.name || el.id || '';
      if (isCheckbox && !name) {
        // Try to find label text for MUI checkboxes
        const muiLabel = el.closest('.MuiFormControlLabel-root');
        if (muiLabel) {
          const labelText = muiLabel.querySelector('.MuiFormControlLabel-label, .MuiTypography-root');
          if (labelText) {
            name = (labelText.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
        }
        // Try aria-label or aria-labelledby
        if (!name) {
          name = el.getAttribute('aria-label') || '';
        }
        if (!name) {
          const labelledBy = el.getAttribute('aria-labelledby');
          if (labelledBy) {
            const labelEl = document.getElementById(labelledBy);
            if (labelEl) name = (labelEl.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
        }
        // Fallback: look for closest label
        if (!name) {
          const closestLabel = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
          if (closestLabel) {
            name = (closestLabel.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
        }
        // Last resort for checkboxes
        if (!name) name = 'checkbox';
      }

      // For ALL inputs (text, textarea, etc.) without name/id, derive from label/placeholder/aria
      if (!isCheckbox && !name) {
        // Try placeholder
        name = (el.getAttribute('placeholder') || '').trim().replace(/\s+/g, '_').slice(0, 50);
        // Try aria-label
        if (!name) {
          name = (el.getAttribute('aria-label') || '').trim().replace(/\s+/g, '_').slice(0, 50);
        }
        // Try aria-labelledby
        if (!name) {
          const labelledBy = el.getAttribute('aria-labelledby');
          if (labelledBy) {
            const labelEl = document.getElementById(labelledBy);
            if (labelEl) name = (labelEl.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
        }
        // Try label[for] or closest label
        if (!name && el.id) {
          const lbl = document.querySelector(`label[for="${CSS.escape(el.id)}"]`);
          if (lbl) name = (lbl.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
        }
        if (!name) {
          const closestLabel = el.closest('label');
          if (closestLabel) {
            name = (closestLabel.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
        }
        // Try title attribute
        if (!name) {
          name = (el.getAttribute('title') || '').trim().replace(/\s+/g, '_').slice(0, 50);
        }
      }

      const value = isCheckbox ? (el.checked ? 'checked' : 'unchecked') : (el.value || '').toString();
      if (!name && !value) return;

      // Detect auto-suggest/typeahead inputs
      const isAutoSuggest = !!(
        el.getAttribute('aria-autocomplete') ||
        el.getAttribute('role') === 'combobox' ||
        el.getAttribute('aria-owns') ||
        el.getAttribute('aria-controls') ||
        el.getAttribute('list') ||
        el.classList.contains('autocomplete') ||
        el.classList.contains('typeahead') ||
        el.classList.contains('autosuggest') ||
        el.closest('[class*="autocomplete"]') ||
        el.closest('[class*="typeahead"]') ||
        el.closest('[class*="autosuggest"]')
      );

      if (!isCheckbox && isTextEntryElement(el)) {
        bufferTextInput(el, {
          name,
          isAutoSuggest,
          selector: cssPath(el),
          strategies: captureStrategies(el)
        });
        return;
      }

      window.recordInput({ name, value: value.slice(0, 80), isCheckbox, isAutoSuggest, selector: cssPath(el), strategies: captureStrategies(el) });
    }, true);

    // Tabbing away or changing a field must emit its terminal value without
    // waiting for the trailing debounce.
    document.addEventListener('focusout', event => flushInputBuffer(event.target), true);
    window.addEventListener('pagehide', flushAllInputs, true);

    // ----- Native select dropdown change capture -----
    document.addEventListener('change', event => {
      flushInputBuffer(event.target);
      const el = event.target;
      if (!el) return;
      
      // Handle native <select> elements
      if (el instanceof HTMLSelectElement) {
        let name = el.name || el.id || '';
        // Derive name from label/aria when name/id are empty
        if (!name) {
          const lbl = getLabel(el);
          // getLabel may return concatenated option texts for <select> - avoid that
          // Instead try explicit label sources first
          const ariaLabel = (el.getAttribute('aria-label') || '').trim();
          if (ariaLabel) {
            name = ariaLabel.replace(/\s+/g, '_').slice(0, 50);
          } else if (el.id) {
            const labelEl = document.querySelector(`label[for="${CSS.escape(el.id)}"]`);
            if (labelEl) name = (labelEl.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
          if (!name) {
            const closestLabel = el.closest('label');
            if (closestLabel) name = (closestLabel.textContent || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
          // Try finding a sibling/parent label element (common pattern: label + select in same form-group)
          if (!name) {
            const formGroup = el.closest('.form-group, .field, .input-group, .form-field, [class*="form"]');
            if (formGroup) {
              const groupLabel = formGroup.querySelector('label, .label, .field-label, .control-label');
              if (groupLabel) {
                const labelText = (groupLabel.textContent || '').trim();
                if (labelText && labelText.length < 60) {
                  name = labelText.replace(/[*:]/g, '').trim().replace(/\s+/g, '_').slice(0, 50);
                }
              }
            }
          }
          if (!name) {
            name = (el.getAttribute('title') || '').trim().replace(/\s+/g, '_').slice(0, 50);
          }
        }
        const selectedOption = el.options[el.selectedIndex];
        const value = selectedOption ? selectedOption.value : '';
        const text = selectedOption ? selectedOption.text : '';
        const label = getLabel(el) || name;

        // Capture ALL available options in this <select> element
        const availableOptions = [];
        for (let i = 0; i < el.options.length; i++) {
          const opt = el.options[i];
          const optText = (opt.text || '').trim();
          const optValue = (opt.value || '').trim();
          // Skip placeholder/empty options (e.g., "-- Select --", "")
          if (!optValue && !optText) continue;
          if (/^-+\s*(select|choose|pick|option)/i.test(optText)) continue;
          availableOptions.push({
            value: optValue.slice(0, 80),
            text: optText.slice(0, 80),
            index: i
          });
        }

        window.recordSelectChange({
          name,
          value: value.slice(0, 80),
          text: text.slice(0, 80),
          label,
          selector: cssPath(el),
          strategies: captureStrategies(el),
          availableOptions: availableOptions.slice(0, 100)
        });
        return;
      }
      
      // Handle input elements with datalist or autocomplete (change fires after selection)
      if (el instanceof HTMLInputElement) {
        const name = el.name || el.id || '';
        const value = (el.value || '').toString();
        const listId = el.getAttribute('list');
        if (listId) {
          // This is a datalist-backed input
          window.recordSelectChange({
            name,
            value: value.slice(0, 80),
            text: value.slice(0, 80),
            label: getLabel(el) || name,
            selector: cssPath(el),
            isDatalist: true,
            strategies: captureStrategies(el)
          });
        }
      }
    }, true);

    // ----- Hover capture for dropdown menus (navbar, menus with submenus) -----
    let lastHoverTarget = null;
    let lastHoverSelector = null;  // Track by selector to prevent duplicates
    let hoverTimeout = null;
    const capturedHovers = new Set();  // Track all captured hovers to prevent duplicates
    
    document.addEventListener('mouseenter', event => {
      const target = event.target;
      if (!target || !(target instanceof HTMLElement)) return;
      
      const tag = target.tagName.toLowerCase();
      const role = target.getAttribute('role') || '';
      const ariaHasPopup = target.getAttribute('aria-haspopup');
      const ariaExpanded = target.getAttribute('aria-expanded');
      const text = (target.innerText || target.textContent || '').trim().split('\n')[0].slice(0, 80);
      const selector = cssPath(target);
      
      // STRICT detection: Only capture hovers that trigger menus/dropdowns
      // 1. Elements with aria-haspopup (standard accessible menus)
      const hasAriaPopup = ariaHasPopup === 'true' || ariaHasPopup === 'menu' || ariaHasPopup === 'listbox';
      
      // 2. Elements inside a menubar that could trigger submenus
      const isInMenubar = target.closest('[role="menubar"]') && (role === 'menuitem' || tag === 'a' || tag === 'button');
      
      // 3. Dropdown toggles (Bootstrap, etc.)
      const isDropdownToggle = target.classList.contains('dropdown-toggle') || 
                                target.getAttribute('data-toggle') === 'dropdown' ||
                                target.getAttribute('data-bs-toggle') === 'dropdown';
      
      // 4. MUI navigation items in AppBar/Toolbar that have expandable content
      const isMuiMenuTrigger = (
        target.closest('.MuiAppBar-root') || 
        target.closest('.MuiToolbar-root') ||
        target.closest('[role="navigation"]')
      ) && (
        target.closest('[aria-haspopup]') ||
        // Check if this element has a sibling/child menu that appears on hover
        target.parentElement?.querySelector('[role="menu"], [role="listbox"], .MuiMenu-root, .MuiPopover-root')
      );
      
      // 5. Nav items that visually expand (common pattern: nav item with nested menu)
      const isExpandableNavItem = (
        target.closest('nav') || target.closest('header')
      ) && (
        hasAriaPopup ||
        target.nextElementSibling?.matches('[role="menu"], .dropdown-menu, .submenu') ||
        target.parentElement?.querySelector(':scope > [role="menu"], :scope > .dropdown-menu, :scope > .submenu')
      );
      
      // Only capture if it's a genuine menu trigger
      const shouldCapture = hasAriaPopup || isInMenubar || isDropdownToggle || isMuiMenuTrigger || isExpandableNavItem;
      
      // Skip if not a menu trigger or no meaningful text
      if (!shouldCapture || !text || text.length < 2) return;
      
      // Create unique key for this hover (selector + text)
      const hoverKey = `${selector}::${text}`;
      
      // Skip if already captured this exact hover
      if (capturedHovers.has(hoverKey)) return;
      
      // Skip if same target (still hovering)
      if (lastHoverTarget === target || lastHoverSelector === selector) return;
      
      // Clear any pending hover timeout
      if (hoverTimeout) clearTimeout(hoverTimeout);
      
      // Delay capturing to filter out passing mouse movements (1.5s dwell time)
      hoverTimeout = setTimeout(() => {
        // Double-check we haven't captured this yet
        if (capturedHovers.has(hoverKey)) return;
        
        lastHoverTarget = target;
        lastHoverSelector = selector;
        capturedHovers.add(hoverKey);  // Mark as captured
        
        window.recordHover({
          tag,
          role,
          text,
          ariaHasPopup,
          ariaExpanded,
          selector,
          strategies: captureStrategies(target)
        });
      }, 1500); // 1.5s dwell time to filter accidental hovers
    }, true);
    
    // Reset hover tracking on mouse leave
    document.addEventListener('mouseleave', event => {
      const target = event.target;
      if (target === lastHoverTarget) {
        lastHoverTarget = null;
        lastHoverSelector = null;
      }
      if (hoverTimeout) {
        clearTimeout(hoverTimeout);
        hoverTimeout = null;
      }
    }, true);

    // ----- Popup/toast detection (existing, debounced) -----
    const handleMutations = debounce(() => {
      const dialogs = document.querySelectorAll(
        '[role="dialog"], [role="alertdialog"], .modal.show, .modal[aria-hidden="false"]'
      );
      dialogs.forEach(d => {
        const heading =
          d.getAttribute('aria-label') ||
          (d.querySelector('h1, h2, h3') && d.querySelector('h1, h2, h3').textContent) ||
          'dialog';
        window.recordModalEvent({ type: 'open', label: (heading || '').trim().slice(0, 80) });
      });

      const alerts = document.querySelectorAll(
        '[role="alert"], .toast.show, .toast:not(.hide)'
      );
      alerts.forEach(a => {
        const text = (a.textContent || '').trim();
        if (text) window.recordToast({ label: text.slice(0, 80) });
      });
    }, 500);

    const observer = new MutationObserver(handleMutations);
    observer.observe(document.documentElement, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ['class', 'aria-hidden', 'role']
    });
  };

  // ========== INSTRUMENT PAGE FUNCTION ==========
  // This function sets up all the recording bindings and listeners for a page
  async function instrumentPage(targetPage, pageId) {
    // Guard: if the page already closed (e.g. instant popup), skip silently
    if (targetPage.isClosed()) {
      console.log(`[info] Page #${pageId} already closed before instrumentation, skipping.`);
      return null;
    }

    console.log(`[info] Instrumenting page #${pageId}: ${targetPage.url() || '(new page)'}`);
    
    // Track this page
    const pageInfo = { page: targetPage, id: pageId, url: targetPage.url() };
    allPages.push(pageInfo);
    
    // Set as active page
    activePage = targetPage;
    
    // ---------- Exposed bindings (from page -> node) ----------
    try {
      await targetPage.exposeBinding('recordClick', async (_source, data) => {
        // Ensure this page is active when event fires
        activePage = targetPage;
        await snap('click', `click_${(data && data.text) || ''}`, {
          type: 'click',
          tag: data && data.tag,
          inputType: data && data.type,
          role: data && data.role,
          text: data && data.text,
          href: data && data.href,
          selector: data && data.selector,
          isDropdownOption: data && data.isDropdownOption,
          isAutoSuggestOption: data && data.isAutoSuggestOption,
          associatedInput: data && data.associatedInput,
          isMenuItem: data && data.isMenuItem,
          isAccordion: data && data.isAccordion,
          isIconButton: data && data.isIconButton,
          buttonId: data && data.buttonId,
          strategies: (data && data.strategies) || [],
          pageId: pageId
        });
      });
    } catch (e) {
      // Binding may already exist if page was reloaded
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordClick on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordFormSubmit', async (_source, data) => {
        activePage = targetPage;
        const submitBtnInfo = data && data.submitButton;
        const metaData = {
          type: 'form_submit',
          formName: data && data.formName,
          pageId: pageId
        };
        
        // Include submit button info if available
        if (submitBtnInfo) {
          metaData.submitButton = {
            tag: submitBtnInfo.tag,
            type: submitBtnInfo.type,
            role: submitBtnInfo.role,
            text: submitBtnInfo.text,
            selector: submitBtnInfo.selector,
            strategies: submitBtnInfo.strategies || []
          };
        }
        
        await snap('form_submit', `form_${(data && data.formName) || ''}`, metaData);
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordFormSubmit on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordModalEvent', async (_source, data) => {
        activePage = targetPage;
        const modalType = (data && data.type) || 'modal';
        const label = (data && data.label) || modalType;
        await snap(`modal_${modalType}`, label, {
          type: 'modal',
          modalType,
          label,
          pageId: pageId
        });
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordModalEvent on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordToast', async (_source, data) => {
        activePage = targetPage;
        const label = (data && data.label) || 'toast';
        await snap('toast', label, {
          type: 'toast',
          label,
          pageId: pageId
        });
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordToast on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordInput', async (_source, data) => {
        activePage = targetPage;
        const isCheckbox = data && data.isCheckbox;
        const isRadio = data && data.isRadio;
        const isAutoSuggest = data && data.isAutoSuggest;
        const labelPrefix = isRadio ? 'radio' : (isCheckbox ? 'checkbox' : 'input');
        const eventType = isRadio ? 'radio' : (isCheckbox ? 'checkbox' : 'input');
        const snapPayload = {
          type: eventType,
          fieldName: data && data.name,
          value: data && data.value,
          isCheckbox: isCheckbox,
          isRadio: isRadio,
          isAutoSuggest: isAutoSuggest || false,
          selector: (data && data.selector) || '',
          strategies: (data && data.strategies) || [],
          pageId: pageId
        };
        // Include radio-specific metadata
        if (isRadio) {
          snapPayload.groupLabel = data.groupLabel || '';
          snapPayload.selectedLabel = data.selectedLabel || '';
          snapPayload.selector = data.selector || '';
        }
        await snap(labelPrefix, `${labelPrefix}_${(data && data.name) || ''}`, snapPayload);
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordInput on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordSelectChange', async (_source, data) => {
        activePage = targetPage;
        await snap('select_change', `select_${(data && data.name) || ''}`, {
          type: 'select_change',
          fieldName: data && data.name,
          value: data && data.value,
          selectedText: data && data.text,
          label: data && data.label,
          selector: data && data.selector,
          isDatalist: data && data.isDatalist,
          strategies: (data && data.strategies) || [],
          availableOptions: (data && data.availableOptions) || [],
          pageId: pageId
        });
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordSelectChange on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordHover', async (_source, data) => {
        activePage = targetPage;
        await snap('hover', `hover_${(data && data.text) || ''}`, {
          type: 'hover',
          tag: data && data.tag,
          role: data && data.role,
          text: data && data.text,
          ariaHasPopup: data && data.ariaHasPopup,
          ariaExpanded: data && data.ariaExpanded,
          selector: data && data.selector,
          strategies: (data && data.strategies) || [],
          pageId: pageId
        });
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordHover on page #${pageId}:`, e.message);
      }
    }

    try {
      await targetPage.exposeBinding('recordHumanMark', async (_source, mark) => {
        activePage = targetPage;
        try {
          const kind = (mark && mark.kind) || 'verification';
          const currentPage = getCurrentPage();
          const payload = {
            kind,
            selector: mark.selector || null,
            label: mark.label || null,
            value: mark.value || null,
            url: mark.url || (currentPage ? currentPage.url() : null),
            step: typeof mark.step === 'number' ? mark.step : step,
            timestamp: new Date().toISOString(),
            source: 'human',
            pageId: pageId
          };

          if (kind === 'popup') humanMarks.popup_marks.push(payload);
          else if (kind === 'mandatory') humanMarks.mandatory_marks.push(payload);
          else if (kind === 'business_rule') humanMarks.business_rule_marks.push(payload);
          else if (kind === 'navigation') humanMarks.navigation_marks.push(payload);
          else humanMarks.verification_marks.push(payload);

          await snap('human_mark', `human_${kind}`, { type: 'human_mark', mark: payload, pageId: pageId });
        } catch (e) {
          console.warn('[warn] recordHumanMark failed:', e.message || e);
        }
      });
    } catch (e) {
      if (!e.message.includes('has been already registered')) {
        console.warn(`[warn] Failed to expose recordHumanMark on page #${pageId}:`, e.message);
      }
    }

    // ---------- Inject client-side listeners ----------
    // Guard: page may have closed during expose-binding phase (fast popups)
    if (targetPage.isClosed()) {
      console.log(`[info] Page #${pageId} closed during binding setup, skipping script injection.`);
      return pageInfo;
    }

    try {
      await targetPage.addInitScript(clientSideScript);
    } catch(e) {
      console.log(`[debug] Could not addInitScript on page #${pageId}: ${e.message}`);
      return pageInfo;
    }

    try {
      await targetPage.evaluate(clientSideScript);
    } catch(e) {
      console.log(`[debug] Could not eval client side script in main frame: ${e.message}`);
    }

    // ---------- Also inject into all frames (for iframe support) ----------
    // Function to inject script into a frame
    async function injectScriptIntoFrame(frame) {
      try {
        await frame.evaluate(clientSideScript);
        console.log(`[info] Injected script into frame: ${frame.url()}`);
      } catch (e) {
        // Frame may not be ready or may be cross-origin
        console.log(`[debug] Could not inject into frame: ${e.message}`);
      }
    }
    
    // Inject into existing frames
    for (const frame of targetPage.frames()) {
      if (frame !== targetPage.mainFrame()) {
        await injectScriptIntoFrame(frame);
      }
    }
    
    // Listen for new frames and inject script
    targetPage.on('frameattached', async frame => {
      console.log(`[info] New frame attached: ${frame.url()}`);
      // Wait for frame to be ready
      try {
        await frame.waitForLoadState('domcontentloaded', { timeout: 5000 });
        await injectScriptIntoFrame(frame);
      } catch (e) {
        console.log(`[debug] Frame injection failed: ${e.message}`);
      }
    });

    // ---------- Page event listeners ----------
    targetPage.on('framenavigated', async frame => {
      if (frame === targetPage.mainFrame()) {
        activePage = targetPage;
        await snap('navigation', 'nav', { type: 'navigation', pageId: pageId });
      } else {
        // Re-inject script into navigated frame
        await injectScriptIntoFrame(frame);
      }
    });

    targetPage.on('domcontentloaded', async () => {
      activePage = targetPage;
      await snap('domcontentloaded', 'dom', { type: 'dom_loaded', pageId: pageId });
    });

    targetPage.on('load', async () => {
      activePage = targetPage;
      await snap('load', 'load', { type: 'load', pageId: pageId });
    });

    targetPage.on('dialog', async dialog => {
      activePage = targetPage;
      await snap('dialog', 'dialog', {
        type: 'dialog',
        message: dialog.message(),
        pageId: pageId
      });
      try { await dialog.dismiss(); } catch { /* ignore */ }
    });

    // Handle page close - switch back to previous page or finalize if last page
    targetPage.on('close', async () => {
      console.log(`[info] Page #${pageId} closed`);
      // Remove from tracked pages
      const idx = allPages.findIndex(p => p.page === targetPage);
      if (idx !== -1) {
        allPages.splice(idx, 1);
      }
      // Switch to the last remaining page
      if (allPages.length > 0) {
        const lastPage = allPages[allPages.length - 1];
        activePage = lastPage.page;
        page = activePage;  // Update legacy reference too
        console.log(`[info] Switched active page to #${lastPage.id}`);
      } else {
        // No more pages - finalize and close browser
        console.log(`[info] All pages closed, finalizing...`);
        activePage = null;
        page = null;
        await finalize('all_pages_closed');
        try {
          if (browser) await browser.close();
        } catch (e) {
          // Browser may already be closing
        }
        process.exit(0);
      }
    });

    return pageInfo;
  }

  // ========== BROWSER AND CONTEXT SETUP ==========
  browser = await firefox.launch({ 
    headless: false,
    args: ['--start-fullscreen', '--kiosk']
  });
  context = await browser.newContext({
    viewport: null  // Use full screen size instead of default viewport
  });

  // Track the initial page ID so we can skip it in the 'page' event handler
  let initialPageId = null;

  // Create and instrument the initial page FIRST
  pageCounter++;
  initialPageId = pageCounter;
  page = await context.newPage();
  await instrumentPage(page, pageCounter);

  // Listen for new pages/popups AFTER creating the first page
  // This ensures we only capture truly NEW windows/popups
  context.on('page', async (newPage) => {
    // Skip if this is the initial page (already instrumented)
    if (allPages.some(p => p.page === newPage)) {
      return;
    }
    
    pageCounter++;
    const newPageId = pageCounter;
    console.log(`\n[info] ========== NEW WINDOW/POPUP DETECTED ==========`);
    console.log(`[info] New page opened (page #${newPageId})`);
    
    // ---- Phase 1: Capture popup metadata ASAP, before it can vanish ----
    let popupUrl = '';
    try { popupUrl = newPage.url(); } catch { /* already gone */ }

    // Register a close handler immediately so we record if it leaves fast
    let popupClosed = newPage.isClosed();
    let popupScreenshot = null;
    if (!popupClosed) {
      newPage.once('close', () => { popupClosed = true; });
    }

    // If already gone, record a minimal event and bail
    if (popupClosed) {
      console.log(`[info] Popup #${newPageId} already closed (url: ${popupUrl || 'unknown'}). Recording event.`);
      events.push({
        reason: 'popup_detected',
        label: `popup_closed_${newPageId}`,
        screenshot: null,
        step: step++,
        timestamp: new Date().toISOString(),
        url: popupUrl,
        type: 'popup_window',
        popupBehavior: 'instant_close',
        pageId: newPageId,
        parentPageId: newPageId - 1
      });
      console.log(`[info] =================================================\n`);
      return;
    }

    try {
      // ---- Phase 2: Wait for content (with a short timeout) ----
      try {
        await newPage.waitForLoadState('domcontentloaded', { timeout: 5000 }).catch(() => {});
      } catch { /* continue anyway */ }

      // Grab the URL again — it may have changed after navigation
      try { popupUrl = newPage.url(); } catch { /* closed during wait */ }

      // ---- Phase 3: Try to screenshot BEFORE heavy instrumentation ----
      // This captures the popup even if addInitScript/exposeBinding will fail
      // (e.g. browser-native PDF viewer, about:blank, chrome-extension pages)
      if (!popupClosed) {
        try {
          const safeLabel = `popup_${newPageId}`;
          const fileName = `step_${String(step).padStart(3, '0')}_${safeLabel}.png`;
          const filePath = path.join(screensDir, fileName);
          await newPage.screenshot({ path: filePath, fullPage: false, timeout: 3000 });
          popupScreenshot = `app_json_${scenario}_screens/${fileName}`;
          console.log(`[snap] popup screenshot -> ${filePath}`);
        } catch (e) {
          console.log(`[debug] Could not screenshot popup #${newPageId}: ${e.message}`);
        }
      }

      // Record the popup event in the timeline (even if we can't fully instrument)
      const popupEvent = {
        reason: 'popup_detected',
        label: `popup_${newPageId}`,
        screenshot: popupScreenshot,
        step: step++,
        timestamp: new Date().toISOString(),
        url: popupUrl,
        type: 'popup_window',
        pageId: newPageId,
        parentPageId: newPageId - 1
      };

      // Detect if this is a PDF or non-HTML resource
      const isPdfLikely = /\.pdf(\?|#|$)/i.test(popupUrl)
        || popupUrl.startsWith('blob:')
        || (popupUrl.includes('viewer') && popupUrl.includes('pdf'));
      if (isPdfLikely) {
        popupEvent.popupBehavior = 'pdf_viewer';
        console.log(`[info] Popup #${newPageId} appears to be a PDF viewer (${popupUrl})`);
      }

      events.push(popupEvent);

      // If the page closed during screenshot, we've still recorded the event
      if (popupClosed || newPage.isClosed()) {
        popupEvent.popupBehavior = popupEvent.popupBehavior || 'closed_after_capture';
        console.log(`[info] Popup #${newPageId} closed after screenshot capture.`);
        console.log(`[info] =================================================\n`);
        return;
      }

      // ---- Phase 4: Full instrumentation (for popups that stay open) ----
      const pageInfo = await instrumentPage(newPage, newPageId);
      
      // Take the full snap (with DOM metadata) now that instrumentation is done
      if (pageInfo && !newPage.isClosed()) {
        await snap('new_window', `new_window_${newPageId}`, { 
          type: 'new_window', 
          pageId: newPageId,
          parentPageId: newPageId - 1
        });
      }
      
      console.log(`[info] New window/popup is now being recorded!`);
    } catch (e) {
      // Popup closed or browser context destroyed — non-fatal
      console.warn(`[warn] Could not fully instrument popup #${newPageId}: ${e.message}`);
      // Ensure we still have an event even on error
      if (!events.some(ev => ev.pageId === newPageId && ev.type === 'popup_window')) {
        events.push({
          reason: 'popup_detected',
          label: `popup_error_${newPageId}`,
          screenshot: popupScreenshot,
          step: step++,
          timestamp: new Date().toISOString(),
          url: popupUrl,
          type: 'popup_window',
          popupBehavior: 'instrumentation_failed',
          error: e.message,
          pageId: newPageId,
          parentPageId: newPageId - 1
        });
      }
    }
    console.log(`[info] =================================================\n`);
  });

  console.log(`[info] Opening base URL: ${baseUrl}`);
  await page.goto(baseUrl);
  await snap('initial', 'initial', { type: 'initial' });

  console.log('\nInteract with the browser to exercise the scenario.');
  console.log('Screenshots will be captured on:');
  console.log('  - Navigations (frame navigated / page load)');
  console.log('  - Major CTA button clicks (heuristic)');
  console.log('  - Form submissions');
  console.log('  - Text inputs');
  console.log('  - Modal/dialog appearances');
  console.log('  - Toast/alert-like elements');
  console.log('  - Human marks (Shift+Click / DblClick / RightClick / Panel toggle)');
  console.log('  - NEW WINDOWS/POPUPS (automatically instrumented!)');
  console.log('\n📌 Multi-page support: New windows/popups are now automatically recorded!');
  console.log('   Right-click menu and all captures work in all windows.');
  console.log('\nClose the browser window or press Ctrl+C in this terminal when you are done.');

  browser.on('disconnected', async () => {
    console.log('\n[info] Browser disconnected, saving JSON log...');
    await finalize('browser_disconnected');
    process.exit(0);
  });

  const handleSigint = async () => {
    console.log('\n[info] Caught SIGINT, closing browser...');
    try {
      if (browser) {
        await browser.close();
      } else {
        await finalize('sigint_no_browser');
        process.exit(0);
      }
    } catch (e) {
      console.warn('[warn] Error while closing browser:', e.message || e);
      await finalize('sigint_error');
      process.exit(1);
    }
  };

  process.on('SIGINT', handleSigint);

  await new Promise(() => {});
})().catch((err) => {
  // The IIFE only settles via rejection (it otherwise waits forever for SIGINT),
  // so translate the most common failure — a missing/mismatched Playwright browser —
  // into a clear, actionable message instead of a raw unhandled-rejection dump.
  const msg = (err && (err.message || String(err))) || '';
  if (/Executable doesn't exist|please run the following command|ms-playwright|playwright install/i.test(msg)) {
    console.error('\n[error] Playwright Firefox is missing or its version does not match the "playwright" package.');
    console.error('[error] ' + msg.split('\n')[0]);
    console.error('[fix]   Run install.bat in this folder, or install the matching browser manually:');
    console.error('[fix]       npx --no-install playwright install firefox');
  } else {
    console.error('\n[error] Recorder failed:', msg);
  }
  process.exit(1);
});
