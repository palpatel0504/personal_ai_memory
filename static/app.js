const API_URL = "http://localhost:8000";

document.addEventListener('DOMContentLoaded', () => {
    
    // UI Elements
    const memoryInput = document.getElementById('memory-input');
    const btnAdd = document.getElementById('btn-add');
    
    const searchInput = document.getElementById('search-input');
    const btnSearch = document.getElementById('btn-search');
    const searchResults = document.getElementById('search-results');
    
    const btnWorking = document.getElementById('btn-working');
    const workingResults = document.getElementById('working-results');
    
    const askInput = document.getElementById('ask-input');
    const btnAsk = document.getElementById('btn-ask');
    const chatHistory = document.getElementById('chat-history');

    // Add Memory
    btnAdd.addEventListener('click', async () => {
        const text = memoryInput.value.trim();
        if (!text) return showToast("Please enter a memory.", true);

        btnAdd.innerHTML = `<i data-lucide="loader" class="spin"></i> Storing...`;
        lucide.createIcons();

        try {
            const res = await fetch(`${API_URL}/add`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text })
            });
            const data = await res.json();
            
            if (res.ok) {
                showToast("Memory stored successfully!");
                memoryInput.value = '';
            } else {
                showToast(data.error || "Failed to store memory", true);
            }
        } catch (e) {
            showToast("Network error trying to add memory", true);
        } finally {
            btnAdd.innerHTML = `<i data-lucide="save"></i> Store`;
            lucide.createIcons();
        }
    });

    // Search Memory
    btnSearch.addEventListener('click', async () => {
        const query = searchInput.value.trim();
        if (!query) return;

        btnSearch.innerHTML = `<i data-lucide="loader" class="spin"></i> Searching...`;
        lucide.createIcons();
        searchResults.classList.remove('hidden');
        searchResults.innerHTML = '<div class="result-item">Searching...</div>';

        try {
            const res = await fetch(`${API_URL}/search?query=${encodeURIComponent(query)}`);
            const data = await res.json();
            
            if (res.ok) {
                if (data.results && data.results.length > 0) {
                    searchResults.innerHTML = data.results.map(r => `<div class="result-item">${r}</div>`).join('');
                } else {
                    searchResults.innerHTML = '<div class="result-item">No memories found.</div>';
                }
            } else {
                searchResults.innerHTML = `<div class="result-item" style="color:var(--danger)">Error: ${data.error}</div>`;
            }
        } catch (e) {
            searchResults.innerHTML = `<div class="result-item" style="color:var(--danger)">Network Error</div>`;
        } finally {
            btnSearch.innerHTML = `<i data-lucide="search"></i> Lookup`;
            lucide.createIcons();
        }
    });

    // View Working Memory
    btnWorking.addEventListener('click', async () => {
        btnWorking.textContent = "Loading...";
        workingResults.classList.remove('hidden');
        
        try {
            const res = await fetch(`${API_URL}/working-memory`);
            const data = await res.json();
            
            if (res.ok) {
                if (data.working_memory && data.working_memory.length > 0) {
                    workingResults.innerHTML = data.working_memory.map(r => `<div class="result-item">${r}</div>`).join('');
                } else {
                    workingResults.innerHTML = '<div class="result-item">Working memory is currently empty.</div>';
                }
            } else {
                workingResults.innerHTML = `<div class="result-item" style="color:var(--danger)">Error: ${data.error}</div>`;
            }
        } catch (e) {
             workingResults.innerHTML = `<div class="result-item" style="color:var(--danger)">Network Error</div>`;
        } finally {
            btnWorking.textContent = "Refresh Context";
        }
    });

    // Chat / Ask
    const askMemory = async () => {
        const query = askInput.value.trim();
        if(!query) return;

        // Add user message
        appendChat(query, 'user');
        askInput.value = '';
        
        // Add loading bot message
        const loadingId = appendChat('Thinking...', 'ai', true);

        try {
            const res = await fetch(`${API_URL}/ask?query=${encodeURIComponent(query)}`);
            const data = await res.json();
            
            const loadingEl = document.getElementById(loadingId);
            if(loadingEl) loadingEl.remove();

            if (res.ok) {
                appendChat(data.answer, 'ai');
            } else {
                appendChat('Error: ' + data.error, 'ai');
            }
        } catch(e) {
            const loadingEl = document.getElementById(loadingId);
            if(loadingEl) loadingEl.remove();
            appendChat('Network error trying to reach the brain.', 'ai');
        }
    };

    btnAsk.addEventListener('click', askMemory);
    askInput.addEventListener('keypress', (e) => {
        if(e.key === 'Enter') askMemory();
    });

    // Helper functions
    function appendChat(text, type, isLoading = false) {
        const div = document.createElement('div');
        div.className = `chat-bubble ${type} animate-in`;
        const id = 'chat-' + Date.now();
        div.id = id;
        
        if(isLoading) {
            div.innerHTML = `<i data-lucide="loader" class="spin"></i> ${text}`;
        } else {
            // Render basic text; mapping newlines to <br> could be added
            div.textContent = text;
        }

        chatHistory.appendChild(div);
        chatHistory.scrollTop = chatHistory.scrollHeight;
        if(isLoading) lucide.createIcons();
        return id;
    }

    function showToast(message, isError = false) {
        const toast = document.getElementById('toast');
        toast.textContent = message;
        toast.className = `toast animate-in ${isError ? 'error' : ''}`;
        setTimeout(() => {
            toast.className = 'toast hidden';
        }, 3000);
    }
    
    // Add simple CSS spin for loader
    const style = document.createElement('style');
    style.innerHTML = `
        .spin { animation: spin 1s linear infinite; }
        @keyframes spin { 100% { transform: rotate(360deg); } }
    `;
    document.head.appendChild(style);
});
