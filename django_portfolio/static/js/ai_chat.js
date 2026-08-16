document.addEventListener('DOMContentLoaded', () => {
  const triggerBtn = document.getElementById('ai-trigger-btn');
  const navAiBtn = document.getElementById('nav-ai-btn');
  const drawer = document.getElementById('ai-drawer');
  const closeBtn = document.getElementById('btn-close-ai');
  const sendBtn = document.getElementById('btn-send-chat');
  const inputField = document.getElementById('chat-input');
  const chatBody = document.getElementById('ai-chat-body');

  function toggleDrawer() {
    drawer.classList.toggle('open');
    if (drawer.classList.contains('open')) {
      inputField.focus();
    }
  }

  if (triggerBtn) triggerBtn.addEventListener('click', toggleDrawer);
  if (navAiBtn) navAiBtn.addEventListener('click', (e) => {
    e.preventDefault();
    toggleDrawer();
  });
  if (closeBtn) closeBtn.addEventListener('click', toggleDrawer);

  function appendMessage(sender, text, sources = []) {
    const bubble = document.createElement('div');
    bubble.className = 'chat-bubble ' + (sender === 'user' ? 'bubble-user' : 'bubble-ai');
    
    // Markdown link & formatting parser
    let formattedText = text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank" style="color:#38bdf8; text-decoration:underline;">$1</a>')
      .replace(/\n/g, '<br>');

    // Attach citation badge if sources are returned
    if (sources && sources.length > 0) {
      formattedText += '<div style="margin-top: 10px; padding-top: 8px; border-top: 1px solid rgba(255,255,255,0.1); font-size: 0.76rem; color: #94a3b8;">';
      formattedText += '<strong>📚 Sumber Rujukan:</strong> ';
      sources.slice(0, 3).forEach(src => {
        formattedText += '<span style="display:inline-block; margin:2px 4px 2px 0; padding:2px 8px; border-radius:4px; background:rgba(59,130,246,0.18); border:1px solid rgba(59,130,246,0.3); color:#60a5fa;">📄 ' + src + '</span>';
      });
      formattedText += '</div>';
    }

    bubble.innerHTML = formattedText;
    chatBody.appendChild(bubble);
    chatBody.scrollTop = chatBody.scrollHeight;
  }

  async function handleSend(userText) {
    const text = userText || inputField.value.trim();
    if (!text) return;

    appendMessage('user', text);
    if (!userText) inputField.value = '';

    // Typing indicator
    const typingBubble = document.createElement('div');
    typingBubble.className = 'chat-bubble bubble-ai';
    typingBubble.id = 'typing-indicator';
    typingBubble.innerHTML = '<em>⚡ Menelusuri data &amp; merespons...</em>';
    chatBody.appendChild(typingBubble);
    chatBody.scrollTop = chatBody.scrollHeight;

    try {
      const response = await fetch('/api/ai/chat/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: text })
      });

      const data = await response.json();
      const indicator = document.getElementById('typing-indicator');
      if (indicator) indicator.remove();

      if (data.status === 'success') {
        appendMessage('ai', data.reply, data.sources_used || []);
      } else {
        appendMessage('ai', 'Maaf, terjadi kendala saat memproses jawaban. Silakan coba lagi.');
      }
    } catch (err) {
      const indicator = document.getElementById('typing-indicator');
      if (indicator) indicator.remove();
      appendMessage('ai', 'Koneksi ke server AI terputus. Pastikan server Django aktif.');
    }
  }

  if (sendBtn) {
    sendBtn.addEventListener('click', () => handleSend());
  }

  if (inputField) {
    inputField.addEventListener('keypress', (e) => {
      if (e.key === 'Enter') handleSend();
    });
  }

  // Quick Chips
  document.querySelectorAll('.quick-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const prompt = chip.getAttribute('data-prompt');
      handleSend(prompt);
    });
  });
});