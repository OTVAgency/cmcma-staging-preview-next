/* Progressive enhancement only: page content, links and review markers are static.
   There are intentionally no fetches, integrations, cookies or stored form data. */
'use strict';

document.documentElement.classList.add('js');

// Sections start hidden in HTML so disabled JavaScript never exposes them.
// Remove disabled sections and matching optional navigation links entirely.
const siteConfig = window.SITE_CONFIG || {};

function applyOrgConfig() {
  const legalName = siteConfig.legalName;
  const mission = siteConfig.missionStatement;
  const email = siteConfig.contactEmail;
  const year = siteConfig.copyrightYear || new Date().getFullYear();

  if (legalName) {
    document.querySelectorAll('[data-site-legal-name]').forEach((node) => {
      node.textContent = legalName;
    });
    document.querySelectorAll('#info-legal-name p').forEach((node) => {
      node.textContent = legalName;
    });
  }

  const heroIntro = siteConfig.heroIntro;
  if (heroIntro) {
    document.querySelectorAll('[data-hero-intro]').forEach((node) => {
      node.textContent = heroIntro;
    });
  }

  const publicMission = siteConfig.publicMissionSummary;
  if (publicMission) {
    document.querySelectorAll('[data-public-mission]').forEach((node) => {
      node.textContent = publicMission;
    });
  }

  if (mission) {
    document.querySelectorAll('[data-site-mission]').forEach((node) => {
      node.textContent = mission;
    });
  }

  if (email) {
    document.querySelectorAll('[data-site-contact-email]').forEach((node) => {
      node.textContent = email;
      if (node.tagName === 'A') node.setAttribute('href', `mailto:${email}`);
    });
    document.querySelectorAll('#info-public-contact a[href^="mailto:"]').forEach((node) => {
      node.textContent = email;
      node.setAttribute('href', `mailto:${email}`);
    });
    document.querySelectorAll('#info-contact-email a[href^="mailto:"]').forEach((node) => {
      node.textContent = email;
      node.setAttribute('href', `mailto:${email}`);
    });
    document.querySelectorAll('a[href^="mailto:comfortmeasures24@gmail.com"]').forEach((node) => {
      node.textContent = email;
      node.setAttribute('href', `mailto:${email}`);
    });
  }

  const copyrightText = legalName ? `© ${year} ${legalName}` : '';
  document.querySelectorAll('[data-site-copyright]').forEach((node) => {
    node.textContent = copyrightText;
  });
  document.querySelectorAll('.footer-bottom').forEach((bottom) => {
    let line = bottom.querySelector('[data-site-copyright]');
    if (!line && copyrightText) {
      line = document.createElement('p');
      line.dataset.siteCopyright = '';
      bottom.insertBefore(line, bottom.firstChild);
    }
    if (line && copyrightText) line.textContent = copyrightText;
  });
}

applyOrgConfig();

function applySectionFlag(selector, enabled) {
  document.querySelectorAll(selector).forEach((element) => {
    if (enabled) element.hidden = false;
    else element.remove();
  });
}
applySectionFlag('[data-fl-disclosure], [data-fl-disclosure-nav]', siteConfig.showFLDisclosure === true);

const banner = document.querySelector('[data-staging-banner]');
const dismissButton = document.querySelector('[data-dismiss-banner]');
if (banner && dismissButton) {
  dismissButton.addEventListener('click', () => {
    // Dismiss this page's banner only; the yellow review markers always remain.
    banner.hidden = true;
    document.querySelector('.brand').focus();
  });
}

const menuButton = document.querySelector('[data-menu-toggle]');
const menu = document.querySelector('#primary-navigation');
if (menuButton && menu) {
  function setMenu(open) {
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.textContent = open ? 'Close menu' : 'Menu';
    menu.classList.toggle('is-open', open);
  }
  menuButton.addEventListener('click', () => {
    setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
  });
  menu.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      setMenu(false);
      menuButton.focus();
    }
  });
}

function isGithubPagesPreview() {
  const host = window.location.hostname || '';
  return host.endsWith('github.io');
}

function currentReturnUrl() {
  const path = window.location.pathname || '';
  const base = path.split('/').pop() || 'index.html';
  const qs = new URLSearchParams(window.location.search);
  qs.delete('thanks');
  qs.delete('form_error');
  const query = qs.toString();
  return query ? `${base}?${query}` : base;
}

function showThanksFromQuery(form, confirmation) {
  const qs = new URLSearchParams(window.location.search);
  if (qs.get('thanks') !== '1' || !confirmation) return;
  form.hidden = true;
  confirmation.hidden = false;
  confirmation.focus();
}

document.querySelectorAll('[data-cmcma-form]').forEach((form) => {
  const confirmation = document.getElementById(form.dataset.confirmation);
  const previewNote = form.querySelector('.form-preview-note');
  const returnInput = form.querySelector('input[name="return_url"]');
  if (returnInput && !returnInput.value) {
    returnInput.value = currentReturnUrl();
  }

  if (isGithubPagesPreview()) {
    if (previewNote) previewNote.hidden = false;
    form.addEventListener('submit', (event) => {
      event.preventDefault();
    });
    return;
  }

  if (previewNote) previewNote.remove();
  showThanksFromQuery(form, confirmation);

  form.addEventListener('submit', async (event) => {
    if (!form.reportValidity()) {
      event.preventDefault();
      return;
    }
    if (form.dataset.ajax !== 'true') return;

    event.preventDefault();
    const body = new FormData(form);
    body.append('ajax', '1');
    try {
      const response = await fetch(form.action, {
        method: 'POST',
        body,
        headers: { Accept: 'application/json' },
      });
      const data = await response.json();
      if (!response.ok || !data.ok) {
        window.alert(data.error || 'Something went wrong. Please try again or email info@cmcma.org.');
        return;
      }
      form.reset();
      if (confirmation) {
        form.hidden = true;
        confirmation.hidden = false;
        confirmation.focus();
      }
    } catch {
      window.alert('Something went wrong. Please try again or email info@cmcma.org.');
    }
  });
});

// Filter the local content inventory; there are no remote searches or embeds.
const library = document.querySelector('[data-content-library]');
if (library) {
  let category = 'all';
  const search = document.getElementById('content-search');
  const buttons = document.querySelectorAll('[data-content-filter]');
  const sections = library.querySelectorAll('[data-library-section]');
  const status = document.getElementById('content-status');

  function filterContent() {
    const query = search.value.trim().toLowerCase();
    let count = 0;
    sections.forEach((section) => {
      let visible = 0;
      section.querySelectorAll('[data-library-item]').forEach((item) => {
        const matchesCategory = category === 'all' || item.dataset.category.split(' ').includes(category);
        const matchesQuery = item.textContent.toLowerCase().includes(query);
        item.hidden = !(matchesCategory && matchesQuery);
        if (!item.hidden) visible += 1;
      });
      section.hidden = visible === 0;
      count += visible;
    });
    status.textContent = count ? `${count} items shown. Highlighted details still need confirmation.` : 'No items match. Try another search or choose All.';
  }
  buttons.forEach((button) => {
    button.addEventListener('click', () => {
      category = button.dataset.contentFilter;
      buttons.forEach((other) => other.setAttribute('aria-pressed', String(other === button)));
      filterContent();
    });
  });
  search.addEventListener('input', filterContent);
  filterContent();
}

const eventFilters = document.querySelectorAll('[data-events-filter]');
if (eventFilters.length) {
  eventFilters.forEach((button) => {
    button.addEventListener('click', () => {
      const selected = button.dataset.eventsFilter;
      document.querySelectorAll('[data-event-group]').forEach((group) => {
        group.hidden = selected !== 'all' && group.dataset.eventGroup !== selected;
      });
      eventFilters.forEach((other) => other.setAttribute('aria-pressed', String(other === button)));
      document.getElementById('events-status').textContent = selected === 'all' ? 'Showing upcoming and past events.' : `Showing ${selected} events.`;
    });
  });
}

document.querySelectorAll('[data-slideshow]').forEach((root) => {
  const slides = [...root.querySelectorAll('[data-slide]')];
  if (!slides.length) return;
  const dots = [...root.querySelectorAll('[data-slideshow-dot]')];
  const captionEl = root.querySelector('[data-slideshow-caption]');
  const status = root.querySelector('[data-slideshow-status]');
  const prev = root.querySelector('[data-slideshow-prev]');
  const next = root.querySelector('[data-slideshow-next]');
  const pauseBtn = root.querySelector('[data-slideshow-pause]');
  const intervalMs = Number(root.dataset.slideshowInterval) || 5000;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let index = 0;
  let timer = null;
  let hoverPaused = false;
  let userPaused = false;
  let touchStartX = null;

  function captionFromSlide(slide) {
    const inner = slide.querySelector('figcaption');
    return inner ? inner.innerHTML : '';
  }

  function show(i) {
    index = (i + slides.length) % slides.length;
    slides.forEach((slide, n) => {
      const active = n === index;
      slide.classList.toggle('is-active', active);
      slide.setAttribute('aria-hidden', String(!active));
      if (reducedMotion) slide.hidden = !active;
    });
    dots.forEach((dot, n) => {
      const active = n === index;
      dot.classList.toggle('is-active', active);
      dot.setAttribute('aria-selected', String(active));
    });
    if (captionEl) captionEl.innerHTML = captionFromSlide(slides[index]);
    if (status) status.textContent = `Slide ${index + 1} of ${slides.length}`;
  }

  function stopTimer() {
    if (timer) window.clearInterval(timer);
    timer = null;
  }

  function startTimer() {
    stopTimer();
    if (hoverPaused || userPaused || reducedMotion || slides.length < 2) return;
    timer = window.setInterval(() => show(index + 1), intervalMs);
  }

  function setPaused(paused) {
    userPaused = paused;
    if (pauseBtn) {
      pauseBtn.setAttribute('aria-pressed', String(paused));
      pauseBtn.textContent = paused ? 'Play' : 'Pause';
      pauseBtn.setAttribute('aria-label', paused ? 'Play slideshow' : 'Pause slideshow');
    }
    if (paused) stopTimer();
    else startTimer();
  }

  dots.forEach((dot, n) => {
    dot.addEventListener('click', () => {
      show(n);
      startTimer();
    });
  });
  prev?.addEventListener('click', () => {
    show(index - 1);
    startTimer();
  });
  next?.addEventListener('click', () => {
    show(index + 1);
    startTimer();
  });
  pauseBtn?.addEventListener('click', () => setPaused(!userPaused));

  root.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft') {
      event.preventDefault();
      show(index - 1);
      startTimer();
    } else if (event.key === 'ArrowRight') {
      event.preventDefault();
      show(index + 1);
      startTimer();
    } else if (event.key === 'Home') {
      event.preventDefault();
      show(0);
      startTimer();
    } else if (event.key === 'End') {
      event.preventDefault();
      show(slides.length - 1);
      startTimer();
    }
  });

  root.addEventListener('mouseenter', () => {
    hoverPaused = true;
    stopTimer();
  });
  root.addEventListener('mouseleave', () => {
    hoverPaused = false;
    startTimer();
  });
  root.addEventListener('focusin', () => {
    hoverPaused = true;
    stopTimer();
  });
  root.addEventListener('focusout', (event) => {
    if (event.relatedTarget && root.contains(event.relatedTarget)) return;
    hoverPaused = false;
    startTimer();
  });

  root.addEventListener(
    'touchstart',
    (event) => {
      touchStartX = event.changedTouches[0]?.screenX ?? null;
    },
    { passive: true }
  );
  root.addEventListener(
    'touchend',
    (event) => {
      const endX = event.changedTouches[0]?.screenX;
      if (touchStartX == null || endX == null) return;
      const delta = endX - touchStartX;
      if (Math.abs(delta) < 40) return;
      show(delta < 0 ? index + 1 : index - 1);
      startTimer();
      touchStartX = null;
    },
    { passive: true }
  );

  if (reducedMotion) pauseBtn?.setAttribute('hidden', '');

  root.setAttribute('tabindex', '0');
  show(0);
  startTimer();
});
