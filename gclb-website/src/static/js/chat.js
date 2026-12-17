// GCLB website chat bubble. Talks to /api/chat (netlify/functions/chat).
// The conversation lives only in this browser tab; nothing is saved.
(function () {
  const PHONE = "228-864-4512";
  const PHONE_HREF = "tel:+12288644512";
  const GREETING =
    "Hi! I can answer questions about Gulf Coast Limb and Brace: our services, hours, insurance, referrals and the PostOp Kit. How can I help?";
  const history = [];
  let busy = false;

  const root = document.createElement("div");
  root.className = "chat-widget";
  root.innerHTML = `
    <button class="chat-launch" type="button" aria-expanded="false" aria-controls="chat-panel">
      <span aria-hidden="true">💬</span><span class="chat-launch-text">Questions? Chat with us</span>
    </button>
    <div class="chat-panel" id="chat-panel" role="dialog" aria-label="Chat with Gulf Coast Limb and Brace" hidden>
      <header class="chat-head">
        <div><strong>GCLB Assistant</strong><span>Automated answers · AI</span></div>
        <button class="chat-close" type="button" aria-label="Close chat">✕</button>
      </header>
      <p class="chat-note">Please don't share health or insurance details here. For anything about your care, call <a href="${PHONE_HREF}">${PHONE}</a>. For emergencies, call 911.</p>
      <div class="chat-log" aria-live="polite"></div>
      <form class="chat-form">
        <label class="visually-hidden" for="chat-input">Your question</label>
        <textarea id="chat-input" rows="1" maxlength="600" placeholder="Ask a question…" required></textarea>
        <button type="submit" aria-label="Send">➤</button>
      </form>
    </div>`;
  document.body.appendChild(root);

  const launch = root.querySelector(".chat-launch");
  const panel = root.querySelector(".chat-panel");
  const log = root.querySelector(".chat-log");
  const form = root.querySelector(".chat-form");
  const input = root.querySelector("textarea");
  const send = form.querySelector("button");

  function esc(s) {
    return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  }

  // Escape first, then turn site paths, phone numbers and the email into links.
  function format(text) {
    let h = esc(text);
    h = h.replace(/(^|[\s(])(\/(?:[a-z0-9-]+\/)*(?:[a-z0-9-]+\.pdf)?)(?=[\s).,;:!?]|$)/gi, (m, pre, path) =>
      path.length > 1 ? `${pre}<a href="${path}">${path}</a>` : m,
    );
    h = h.replace(/\b228-864-4512\b/g, `<a href="${PHONE_HREF}">${PHONE}</a>`);
    h = h.replace(/\binfo@gclimbandbrace\.com\b/g, '<a href="mailto:info@gclimbandbrace.com">info@gclimbandbrace.com</a>');
    return h.replace(/\n/g, "<br>");
  }

  function bubble(role, text) {
    const el = document.createElement("div");
    el.className = "chat-msg " + (role === "user" ? "from-user" : "from-bot");
    el.innerHTML = format(text);
    log.appendChild(el);
    log.scrollTop = log.scrollHeight;
    return el;
  }

  function open(show) {
    panel.hidden = !show;
    root.classList.toggle("open", show);
    launch.setAttribute("aria-expanded", String(show));
    if (show) {
      if (!log.children.length) bubble("assistant", GREETING);
      input.focus();
    } else {
      launch.focus();
    }
  }

  launch.addEventListener("click", () => open(panel.hidden));
  root.querySelector(".chat-close").addEventListener("click", () => open(false));
  root.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !panel.hidden) open(false);
  });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      form.requestSubmit();
    }
  });
  input.addEventListener("input", () => {
    input.style.height = "auto";
    input.style.height = Math.min(input.scrollHeight, 110) + "px";
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const q = input.value.trim();
    if (!q || busy) return;
    busy = true;
    send.disabled = true;
    input.value = "";
    input.style.height = "auto";
    bubble("user", q);
    history.push({ role: "user", content: q });

    const out = bubble("assistant", "");
    out.classList.add("typing");
    out.innerHTML = "<span></span><span></span><span></span>";
    let text = "";
    let ok = false;
    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ messages: history }),
      });
      if (!res.ok || !res.body) throw new Error(String(res.status));
      const reader = res.body.getReader();
      const dec = new TextDecoder();
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        text += dec.decode(value, { stream: true });
        out.classList.remove("typing");
        out.innerHTML = format(text);
        log.scrollTop = log.scrollHeight;
      }
      ok = text.length > 0;
    } catch (err) {
      text = `Sorry, chat isn't available right now. Please call our office at ${PHONE}.`;
    }
    out.classList.remove("typing");
    out.innerHTML = format(text || `Please call our office at ${PHONE}.`);
    if (ok) history.push({ role: "assistant", content: text });
    else history.pop(); // drop the unanswered question so a retry starts clean
    busy = false;
    send.disabled = false;
    input.focus();
  });
})();
