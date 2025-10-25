<!doctype html>
<html lang="en">

<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title>Run Output Viewer</title>
    <style>
        :root {
            --bg: #0f1724;
            --panel: #0b1220;
            --accent: #7c3aed;
            --muted: #94a3b8;
            --text: #e6eef8;
            --success: #16a34a;
            font-family: Inter, system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
        }

        * {
            box-sizing: border-box
        }

        body {
            margin: 24px;
            background: linear-gradient(180deg, #071022, #071426);
            color: var(--text)
        }

        .viewer {
            max-width: 900px;
            margin: 0 auto;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 12px 36px rgba(2, 6, 23, 0.7)
        }

        .header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 14px 16px;
            background: linear-gradient(90deg, #061125, #0b1220)
        }

        .title {
            display: flex;
            gap: 12px;
            align-items: center
        }

        .dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: var(--accent);
            box-shadow: 0 0 12px var(--accent, teal)
        }

        h1 {
            font-size: 15px;
            margin: 0
        }

        .controls {
            display: flex;
            gap: 8px;
            align-items: center
        }

        button {
            background: transparent;
            border: 1px solid rgba(255, 255, 255, 0.06);
            color: var(--text);
            padding: 8px 10px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600
        }

        button.ghost {
            background: transparent;
            border: 1px solid rgba(255, 255, 255, 0.04)
        }

        .panel {
            background: var(--panel);
            padding: 16px 14px;
            display: flex;
            gap: 12px;
            align-items: flex-start
        }

        pre {
            margin: 0;
            white-space: pre-wrap;
            word-break: break-word;
            line-height: 1.45;
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, "Roboto Mono", "Liberation Mono", monospace;
            font-size: 13px;
            color: var(--text)
        }

        .meta {
            min-width: 220px;
            padding: 8px;
            border-radius: 8px;
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.02), transparent);
            border: 1px solid rgba(255, 255, 255, 0.02)
        }

        .meta p {
            margin: 6px 0;
            color: var(--muted);
            font-size: 13px
        }

        .output {
            flex: 1;
            padding: 10px;
            border-radius: 8px;
            background: #07111a;
            border: 1px solid rgba(255, 255, 255, 0.03);
            overflow: auto;
            max-height: 420px
        }

        .line {
            display: block;
            padding: 2px 6px;
            border-radius: 6px
        }

        .line.info {
            color: #9fb7ff
        }

        .line.note {
            color: var(--muted)
        }

        .line.warn {
            color: #f59e0b
        }

        .line.ok {
            color: var(--success)
        }

        .small {
            font-size: 12px;
            color: var(--muted)
        }

        .actions {
            display: flex;
            gap: 8px
        }

        textarea {
            display: none
        }

        @media (max-width:760px) {
            .meta {
                display: none
            }
        }
    </style>
</head>

<body>
    <div class="viewer" role="region" aria-label="Code run output">
        <div class="header">
            <div class="title">
                <span class="dot" aria-hidden="true"></span>
                <h1>Run Output</h1>
            </div>

            <div class="controls" role="toolbar" aria-label="Output controls">
                <div class="actions">
                    <button id="copyBtn" title="Copy output">Copy</button>
                    <button id="downloadBtn" title="Download output">Download</button>
                    <button id="toggleBtn" class="ghost" title="Collapse/expand output">Collapse</button>
                </div>
            </div>
        </div>

        <div class="panel">
            <aside class="meta" aria-hidden="true">
                <p class="small"><strong>Command:</strong></p>
                <p class="small">python -u "c:\Users\DELL\Videos\Captures\XQL\yo.py"</p>
                <p class="small" style="margin-top:10px"><strong>Exit status:</strong></p>
                <p class="small ok">Exited with code=0</p>
                <p class="small" style="margin-top:10px;color:var(--muted)">Duration: 0.167s</p>
            </aside>

            <main class="output" id="output" tabindex="0" aria-live="polite">
                <!-- Rendered lines -->
                <pre id="preContent" aria-label="Program output">
Comparing dogs (both species: Canis familiaris):
- Dog A: breed=Labrador, age=3
- Dog B: breed=Beagle, age=2
- Breeds differ: Labrador vs Beagle
  - Labrador -> size: Large, temperament: Friendly, active
  - Beagle -> size: Medium, temperament: Curious, merry
- Age difference: 1 year(s)

[Done] exited with code=0 in 0.167 seconds
        </pre>
            </main>
        </div>
    </div>

    <textarea id="clipboardArea" aria-hidden="true"></textarea>

    <script>
        const pre = document.getElementById('preContent');
        const copyBtn = document.getElementById('copyBtn');
        const dlBtn = document.getElementById('downloadBtn');
        const toggleBtn = document.getElementById('toggleBtn');
        const output = document.getElementById('output');
        const clipboardArea = document.getElementById('clipboardArea');

        copyBtn.addEventListener('click', async () => {
            const text = pre.textContent.trim();
            try {
                await navigator.clipboard.writeText(text);
                copyBtn.textContent = 'Copied';
                setTimeout(() => copyBtn.textContent = 'Copy', 1400);
            } catch (err) {
                // Fallback
                clipboardArea.value = text;
                clipboardArea.select();
                document.execCommand('copy');
                copyBtn.textContent = 'Copied';
                setTimeout(() => copyBtn.textContent = 'Copy', 1400);
            }
        });

        dlBtn.addEventListener('click', () => {
            const blob = new Blob([pre.textContent.trim()], { type: 'text/plain;charset=utf-8' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'run-output.txt';
            document.body.appendChild(a);
            a.click();
            a.remove();
            URL.revokeObjectURL(url);
        });

        let collapsed = false;
        toggleBtn.addEventListener('click', () => {
            collapsed = !collapsed;
            output.style.display = collapsed ? 'none' : 'block';
            toggleBtn.textContent = collapsed ? 'Expand' : 'Collapse';
            toggleBtn.setAttribute('aria-pressed', collapsed);
        });

        // Optional: pretty-line classification (simple heuristics)
        (function colorize() {
            const lines = pre.textContent.split('\n').map(l => l.replace(/\t/g, '  '));
            pre.innerHTML = '';
            lines.forEach(line => {
                const span = document.createElement('span');
                span.className = 'line';
                if (/error|failed|traceback/i.test(line)) span.classList.add('warn');
                else if (/\[done\]|\[ok\]|exited with code=0/i.test(line)) span.classList.add('ok');
                else if (/^\- /.test(line)) span.classList.add('info');
                else span.classList.add('note');
                span.textContent = line || '\u00A0';
                pre.appendChild(span);
                pre.appendChild(document.createTextNode('\n'));
            });
        })();
    </script>
</body>

</html>
