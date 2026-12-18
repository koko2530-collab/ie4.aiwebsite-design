/* ie4.ai labs — small interactions */
{
  // mobile menu
  const hdr = document.querySelector('.site-header');
  const burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', () => {
    const open = hdr.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });

  // reveal on scroll
  const items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { threshold: .12 });
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('in'));

  const okEmail = v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);

  // footer newsletter (hook up to your email service later)
  document.querySelectorAll('.f-form').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    const inp = f.querySelector('input'), msg = f.parentElement.querySelector('.f-msg');
    if (!okEmail(inp.value.trim())) { msg.textContent = 'Please enter a valid email.'; inp.focus(); return; }
    msg.textContent = 'Thanks — you’re on the list.'; f.reset();
  }));

  // contact form (hook up to Formspree / an API route later)
  const cf = document.getElementById('ct-form');
  if (cf) {
    const role = new URLSearchParams(location.search).get('role');
    if (role) {
      document.getElementById('c-topic').value = 'Careers';
      document.getElementById('c-msg').value = `I'd like to apply for the ${role} position.\n\n`;
    }
    cf.addEventListener('submit', e => {
      e.preventDefault();
      const ok = cf.querySelector('.ct-ok');
      const name = cf.querySelector('#c-name'), em = cf.querySelector('#c-email'), m = cf.querySelector('#c-msg');
      if (!name.value.trim()) { ok.textContent = 'Please add your name.'; name.focus(); return; }
      if (!okEmail(em.value.trim())) { ok.textContent = 'Please enter a valid email.'; em.focus(); return; }
      if (!m.value.trim()) { ok.textContent = 'Please write a short message.'; m.focus(); return; }
      ok.textContent = 'Thanks — your message is ready. We’ll be in touch soon.';
      cf.reset();
    });
  }

  // ambigram flip
  const amb = document.querySelector('.amb-box');
  if (amb) amb.addEventListener('click', () => amb.classList.toggle('flip'));
}
