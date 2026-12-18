// Shared UI helpers for LawConnect frontend pages
(function initLawConnectUI() {
    const currentPage = window.location.pathname.split("/").pop() || "index.html";
  
    document.querySelectorAll(".nav-links a").forEach((link) => {
      const href = link.getAttribute("href");
      if (href === currentPage) {
        link.classList.add("active");
      }
    });
  
    const toggleBtn = document.getElementById("navToggle");
    const navLinks = document.getElementById("navLinks");
    if (toggleBtn && navLinks) {
      toggleBtn.addEventListener("click", () => {
        navLinks.classList.toggle("open");
      });
    }
  })();
  
  function avatarFallback(name) {
    const encoded = encodeURIComponent(name || "Advocate");
    return `https://ui-avatars.com/api/?name=${encoded}&background=1e3a8a&color=fff&size=128`;
  }
  
  function showToast(message) {
    let toast = document.getElementById("lcToast");
    if (!toast) {
      toast = document.createElement("div");
      toast.id = "lcToast";
      toast.className = "toast";
      document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.add("show");
    clearTimeout(window.__lcToastTimer);
    window.__lcToastTimer = setTimeout(() => toast.classList.remove("show"), 3000);
  }
  