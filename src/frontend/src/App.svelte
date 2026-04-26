<script>
    import DiffChanges from './components/DiffChanges.svelte';
    import ChangedFiles from './components/ChangedFiles.svelte';
    import ProjectDir from './components/ProjectDir.svelte';
    import Commit from './components/Commit.svelte';
    import { getDesktopAPI } from './lib/apiDesktop.js';
    import { onMount, onDestroy } from 'svelte';
    
    let api = null;
    let selectedFile = null
    let repoPath = null;
    let arraysOfChangedFiles = [];
    let currentCode = '';
    let refreshInterval = null;

    function parseGitStatus(output) {
        if (!output) return [];
        const lines = output.trim().split('\n');
        return lines.map(line => {
            const status = line.substring(0, 2).trim();
            const file = line.substring(2).trim();
            let state = 'edited';
            if (status === 'D') state = 'deleted';
            else if (status === 'A') state = 'added';
            else if (status === 'M') state = 'edited';
            else if (status === '??') state = 'untracked';
            return { file, state };
        });
    }

    // HANDLERS

    async function handleSelectFile(event) {
        selectedFile = event.detail;
        if (api && typeof api.getDiffContent === 'function' && repoPath && selectedFile) {
            currentCode = await api.getDiffContent(repoPath, selectedFile);
        }
    }

    async function fetchDiffFiles() {
        if (api && typeof api.getDiffFiles === 'function' && repoPath) {
            const result = await api.getDiffFiles(repoPath);
            arraysOfChangedFiles = parseGitStatus(result);
        } else {
            console.log('API not available - running in browser?');
        }
    }

    async function handleProjectOpen(event) {
        repoPath = event.detail;
        
        if (refreshInterval) {
            clearInterval(refreshInterval);
        }
        refreshInterval = setInterval(fetchDiffFiles, 5000);
        
        await fetchDiffFiles();
    }

    $: currentCode = currentCode

    onMount(async () => {
        api = await getDesktopAPI();
    });

    onDestroy(() => {
        if (refreshInterval) {
            clearInterval(refreshInterval);
        }
    });
</script>

<main>
    <ProjectDir on:open={handleProjectOpen}/>
    <section class="main">
        <section class="sidebar">
            <ChangedFiles
                {arraysOfChangedFiles}
                {selectedFile}
                on:select={handleSelectFile}
            />
            <Commit {repoPath}/>
        </section>
        
        <section class="diffChanges">
            <DiffChanges
                file={selectedFile}
                code={currentCode}
            />
        </section>
    </section>
</main>

<style>
    main {
        display: flex;
        flex-direction: column;
        gap: 5px;
        
        .main {
            display: flex;
            gap: 5px;
            
            .sidebar {
                min-width: 250px;
                resize: horizontal;
                overflow-x: auto;
            }
            
            .diffChanges {
                flex: 1;
            }
        }
    }
</style>