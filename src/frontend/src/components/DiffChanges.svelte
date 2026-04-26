<script>
    export let file = ''
    export let code = '';

    function parseCode(code) {
        if (!code) return [];
        const lines = code.split('\n');
        return lines
            .filter(line => {
                if (line.startsWith('diff --git')) return false;
                if (line.startsWith('index ')) return false;
                if (line.startsWith('---')) return false;
                if (line.startsWith('+++')) return false;
                return true;
            })
            .map(line => {
                let type = 'context';
                if (line.startsWith('+')) {
                    type = 'added';
                } else if (line.startsWith('-')) {
                    type = 'removed';
                } else if (line.startsWith('@@')) {
                    type = 'header';
                }
                return { text: line, type };
            });
    }
    
    $: parsedLines = parseCode(code);
</script>

<main>
    <span>{file}</span>
    <section>
{#each parsedLines as line, index}
<pre class={line.type}>{line.text}</pre>
{/each}
    </section>
</main>

<style>
    main {
        display: flex;
        flex-direction: column;
        gap: 10px;
        
        padding: 10px 20px;
        border: 2px solid var(--border);
        overflow: hidden;
        height: calc(100vh - 76px);
        border-radius: var(--radius);
        overflow: auto;
        
        section {
            pre {
                white-space: pre-wrap;
                user-select: text;
                cursor: text;
                
                margin: 0;
                line-height: 1.4;
                font-size: 0.9rem;
                font-family: var(--font);
            }
            
            .added {
                background-color: var(--added);
            } .removed {
                background-color: var(--deleted);
            } .header {
                background-color: var(--untracked);
            } .context {
                color: var(--text);
            }
        }
    }
</style>