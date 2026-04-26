<script>
    import { createEventDispatcher, onMount } from 'svelte';
    
    export let arraysOfChangedFiles = [];
    export let selectedFile = null;
    
    const dispatch = createEventDispatcher();
    let api = null;
    
    function handleSelect(file) {
        dispatch('select', file);
    }
</script>

<main>
    {#if arraysOfChangedFiles}
        <div class="diff">
            {#each arraysOfChangedFiles as file}
                <button
                    class:active={selectedFile === file.file}
                    style="background-color: var(--{file.state})"
                    on:click={() => handleSelect(file.file)}
                >
                    <span class:active={selectedFile === file.file}>{file.file}</span>
                </button>
            {/each}
        </div>
    {:else}
        <p>No changes</p>
    {/if}
</main>

<style>
    main {
        min-width: auto;
        height: calc(100vh - 15.6rem);
        border: 2px solid var(--border);
        border-radius: var(--radius);
        overflow: hidden;
        
        .diff {
            display: flex;
            flex-direction: column;
            overflow-y: auto;
            scrollbar-width: none;
            height: calc(100vh - 15.6rem);
            overflow-x: hidden;
            
            button {
                padding: 0;
                text-align: left;
                border: none;
                font-family: var(--font);
                color: var(--text);
                cursor: pointer;
                width: 100%;
                display: block;
                background-color: transparent;
                
                span {
                    display: block;
                    width: 100%;
                    padding: 5px;
                    transition: transform 0.1s ease;
                    white-space: nowrap;
                    overflow: hidden;
                    text-overflow: ellipsis;
                    box-sizing: border-box;
                }

                &:focus {
                    outline: none;
                }

                &:not(.active):hover span {
                    transform: translateX(4px);
                }

                span.active {
                    transform: translateX(6px);
                }
            }
        }
    }
</style>