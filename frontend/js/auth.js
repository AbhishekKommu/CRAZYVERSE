/* Login and register forms. */
(function () {
  const form = document.getElementById("auth-form");
  if (!form) return;
  const mode = form.dataset.mode;
  const errorEl = document.getElementById("form-error");
  const next = new URLSearchParams(location.search).get("next");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    errorEl.textContent = "";
    const btn = form.querySelector("button[type=submit]");
    btn.disabled = true;
    const fd = Object.fromEntries(new FormData(form));
    try {
      const body = mode === "register"
        ? { username: fd.username, email: fd.email, password: fd.password }
        : { identifier: fd.identifier, password: fd.password };
      await CV.api(`/auth/${mode}`, { method: "POST", body });
      location.href = next && next.startsWith("/") ? next : "/dashboard.html";
    } catch (err) {
      errorEl.textContent = err.message;
      btn.disabled = false;
    }
  });
})();
