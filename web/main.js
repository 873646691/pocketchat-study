document.addEventListener('DOMContentLoaded', function() {
  const chatDiv = document.getElementById('chat');
  const input = document.getElementById('msg');
  const btn = document.getElementById('send');

  function append(text) {
    const p = document.createElement('p');
    p.textContent = text;
    chatDiv.appendChild(p);
    chatDiv.scrollTop = chatDiv.scrollHeight;
  }

  btn.addEventListener('click', async function() {
    const msg = input.value.trim();
    if (!msg) return;
    append('You: ' + msg);
    input.value = '';

    try {
      const resp = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: msg })
      });
      const data = await resp.json();
      append('Bot: ' + (data.reply ?? '无回应'));
    } catch (e) {
      append('Bot: (网络错误)');
    }
  });
});
