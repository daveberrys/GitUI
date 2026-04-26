<script>
    import { onMount } from "svelte";
    import { getDesktopAPI } from "../lib/apiDesktop";
    
    let api;
    let commitMessage = "";
    let commitDescription = "";
    export let repoPath;
    
    async function commit() {
        if (commitMessage.trim() === "") return console.error("Please provide a commit message.");
        
        console.log(`Committing: ${commitMessage}\nDescription: ${commitDescription}`);
        await api.commitRepo(repoPath, commitMessage, commitDescription);
        
        // empties the value
        commitMessage = "";
        commitDescription = "";
    }
    
    async function pull() {
        await api.pullRepo(repoPath);
    }
    
    async function push() {
        await api.pushRepo(repoPath);
    }
    
    onMount(async () => {
        api = await getDesktopAPI();
    })
</script>

<main>
    <input type="text" placeholder="removed AGENTS.md" bind:value={commitMessage}>
    <textarea class="description" placeholder="let's balance it out a bit shall we?" bind:value={commitDescription}></textarea>
    
    <section>
        <button on:click={pull}>Pull</button>
        <button on:click={push}>Push</button>
        <button on:click={commit} style="flex: 1;">Commit</button>
    </section>
</main>

<style>
    main {
        display: flex;
        flex-direction: column;
        gap: 5px;
        margin-top: 10px;
        
        section {
            display: flex;
            gap: 5px;
        }
        
        input, textarea, button {
            border: 2px solid var(--border);
            background: var(--background);
            font-family: var(--font);
            color: var(--text);
            padding: 5px;
            border-radius: var(--radius);
            resize: none;
        }

        .description {
            height: 6rem;
        }
        
        input:focus, textarea:focus, button:hover, button:focus {
            outline: none;
            filter: brightness(120%);
        }

        button:hover {
            cursor: pointer;
        }
    }
</style>