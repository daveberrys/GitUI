<script>
    import { createEventDispatcher } from 'svelte';

    const dispatch = createEventDispatcher();
    let projectPath = "";

    function openProject() {
        if (!projectPath) return;
        dispatch('open', projectPath);
    }
</script>

<main>
    <input
        type="text"
        bind:value={projectPath}
        placeholder="/mnt/The Other Disk/Other Stuff/Github Stuff/GitUI"
    />
    <button on:click={openProject}>Open</button>
</main>

<style>
    main {
        display: flex;
        align-items: center;
        gap: 5px;
        
        input, button {
            border: 2px solid var(--border);
            background: var(--background);
            font-family: var(--font);
            color: var(--text);
            padding: 5px;
            border-radius: var(--radius);
        }
        
        input {
            flex: 1;
        }
        
        input:focus, button:hover {
            outline: none;
            filter: brightness(120%);
        }

        button:hover {
            cursor: pointer;
        }
    }
</style>