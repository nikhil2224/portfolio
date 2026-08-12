/**
 * NIKHIL CS — PYTHON FULL STACK DEVELOPER PORTFOLIO
 * Clean, Light Futuristic Engine
 */

document.addEventListener('DOMContentLoaded', () => {
  'use strict';

  // -------------------------------------------------------------------------
  // 01. FLOATING NAVBAR SCROLL SPY & STICKY BEHAVIOR
  // -------------------------------------------------------------------------
  const navLinks = document.querySelectorAll('.nav-link');
  const sections = document.querySelectorAll('section[id]');

  const handleScrollSpy = () => {
    const scrollY = window.scrollY + 200;

    sections.forEach((section) => {
      const sectionTop = section.offsetTop;
      const sectionHeight = section.offsetHeight;
      const sectionId = section.getAttribute('id');

      if (scrollY >= sectionTop && scrollY < sectionTop + sectionHeight) {
        navLinks.forEach((link) => {
          link.classList.remove('active');
          if (link.getAttribute('href') === `#${sectionId}`) {
            link.classList.add('active');
          }
        });
      }
    });
  };
  window.addEventListener('scroll', handleScrollSpy, { passive: true });

  // -------------------------------------------------------------------------
  // 02. MOBILE NAVIGATION DRAWER
  // -------------------------------------------------------------------------
  const menuToggleBtn = document.getElementById('menuToggleBtn');
  const mobileDrawer = document.getElementById('mobileDrawer');
  const drawerCloseBtn = document.getElementById('drawerCloseBtn');
  const drawerOverlay = document.getElementById('drawerOverlay');
  const drawerLinks = document.querySelectorAll('.drawer-link');

  const openDrawer = () => {
    if (mobileDrawer) mobileDrawer.classList.add('open');
    if (drawerOverlay) drawerOverlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  };

  const closeDrawer = () => {
    if (mobileDrawer) mobileDrawer.classList.remove('open');
    if (drawerOverlay) drawerOverlay.classList.remove('active');
    document.body.style.overflow = '';
  };

  if (menuToggleBtn) menuToggleBtn.addEventListener('click', openDrawer);
  if (drawerCloseBtn) drawerCloseBtn.addEventListener('click', closeDrawer);
  if (drawerOverlay) drawerOverlay.addEventListener('click', closeDrawer);

  drawerLinks.forEach((link) => {
    link.addEventListener('click', closeDrawer);
  });

  // -------------------------------------------------------------------------
  // 03. PROJECT MODAL CONTROLLER (3 DETAILED CV PROJECTS)
  // -------------------------------------------------------------------------
  const projectsData = {
    noria: {
      title: 'NORIA PERFUME',
      category: 'E-COMMERCE WEBSITE',
      image: 'assets/images/noria-preview.png',
      description: 'Built a modern, responsive perfume e-commerce site with a premium product showcase and detailed product information.',
      features: [
        'Premium product showcase',
        'Detailed product information',
        'Smooth animations',
        'Interactive UI',
        'Responsive layouts',
        'Vercel deployment'
      ],
      tech: ['HTML', 'CSS', 'JavaScript', 'Vercel'],
      liveUrl: 'https://noria-perfume.vercel.app/'
    },
    vividhut: {
      title: 'VIVIDHUT',
      category: 'CORPORATE TECHNOLOGY WEBSITE',
      image: 'assets/images/vividhut-preview.png',
      description: 'Built a responsive corporate website with a modern UI using Next.js, TypeScript, and Tailwind CSS.',
      features: [
        'Media production',
        'Digital marketing',
        'AI content creation',
        'Service-focused sections',
        'Responsive design'
      ],
      tech: ['Next.js', 'TypeScript', 'Tailwind CSS'],
      liveUrl: 'https://vividhut.com/'
    },
    royalhotel: {
      title: 'ROYAL HOTEL WEBSITE',
      category: 'FULL STACK / HOSPITALITY',
      image: 'assets/images/royal-hotel-preview.png',
      description: 'Developed a Flask-based dynamic hotel website using Jinja templates.',
      features: [
        'Room booking',
        'Room management',
        'Dynamic hotel information',
        'Dynamic room information pages'
      ],
      tech: ['Python', 'Flask', 'Jinja'],
      liveUrl: 'https://hotel-booking-ashy-two.vercel.app/'
    }
  };

  const projectModal = document.getElementById('projectModal');
  const modalCloseBtn = document.getElementById('modalCloseBtn');
  const modalDynamicContent = document.getElementById('modalDynamicContent');

  const openProjectModal = (projectId) => {
    const data = projectsData[projectId];
    if (!data || !modalDynamicContent) return;

    modalDynamicContent.innerHTML = `
      <div style="position: relative; margin-bottom: 1.5rem; border-radius: var(--radius-md); overflow: hidden; border: 1px solid var(--border-color); background: #F1F3F9;">
        <img src="${data.image}" alt="${data.title}" style="width: 100%; height: auto; display: block;">
        <span style="position: absolute; top: 1rem; left: 1rem; padding: 0.35rem 0.8rem; background: var(--white); border: 1px solid var(--border-color); border-radius: var(--radius-pill); font-family: var(--font-mono); font-size: 0.72rem; color: var(--primary-pink); font-weight: 700;">
          ${data.category}
        </span>
      </div>

      <h3 style="font-family: var(--font-display); font-size: 1.85rem; font-weight: 800; color: var(--dark-text); margin-bottom: 0.75rem;">
        ${data.title}
      </h3>

      <p style="font-size: 1rem; color: var(--secondary-text); line-height: 1.65; margin-bottom: 1.5rem;">
        ${data.description}
      </p>

      ${data.features ? `
        <h4 style="font-family: var(--font-display); font-size: 1.1rem; font-weight: 800; color: var(--dark-text); margin-bottom: 0.75rem;">
          FEATURES & HIGHLIGHTS
        </h4>
        <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.45rem; margin-bottom: 1.5rem;">
          ${data.features.map(f => `<li style="font-size: 0.9rem; color: var(--dark-text); display: flex; align-items: center; gap: 0.5rem;"><span style="color: var(--primary-pink); font-weight: 900;">✓</span> ${f}</li>`).join('')}
        </ul>
      ` : ''}

      <h4 style="font-family: var(--font-display); font-size: 1.1rem; font-weight: 800; color: var(--dark-text); margin-bottom: 0.75rem;">
        TECHNOLOGIES
      </h4>
      <div style="display: flex; flex-wrap: wrap; gap: 0.45rem; margin-bottom: 2rem;">
        ${data.tech.map(t => `<span class="tech-tag-pill">${t}</span>`).join('')}
      </div>

      <div style="display: flex; align-items: center; gap: 1rem; flex-wrap: wrap;">
        ${data.liveUrl ? `
          <a href="${data.liveUrl}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="padding: 0.75rem 1.5rem;">
            <span>VISIT LIVE WEBSITE ↗</span>
          </a>
        ` : ''}
        <button class="btn-secondary" onclick="document.getElementById('modalCloseBtn').click();" style="padding: 0.75rem 1.5rem;">
          <span>CLOSE</span>
        </button>
      </div>
    `;

    if (projectModal) {
      projectModal.classList.add('active');
      document.body.style.overflow = 'hidden';
    }
  };

  const closeProjectModal = () => {
    if (projectModal) {
      projectModal.classList.remove('active');
      document.body.style.overflow = '';
    }
  };

  document.querySelectorAll('.btn-open-modal').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      const projId = btn.getAttribute('data-project');
      if (projId) openProjectModal(projId);
    });
  });

  if (modalCloseBtn) modalCloseBtn.addEventListener('click', closeProjectModal);
  if (projectModal) {
    projectModal.addEventListener('click', (e) => {
      if (e.target === projectModal) closeProjectModal();
    });
  }

  // Escape key listener
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeProjectModal();
      closeDrawer();
    }
  });

  // -------------------------------------------------------------------------
  // 04. REAL-TIME EMAIL NOTIFICATION INTEGRATION (nikhilcs526@gmail.com)
  // -------------------------------------------------------------------------
  const contactForm = document.getElementById('contactForm');
  const formStatus = document.getElementById('formStatus');
  const submitBtn = document.getElementById('submitBtn');

  if (contactForm && formStatus && submitBtn) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      const name = document.getElementById('userName').value.trim();
      const email = document.getElementById('userEmail').value.trim();
      const subject = document.getElementById('userSubject').value.trim();
      const message = document.getElementById('userMessage').value.trim();

      // Validation
      if (!name || !email || !subject || !message) {
        formStatus.className = 'form-status error';
        formStatus.style.display = 'block';
        formStatus.textContent = 'Please fill out all required fields.';
        return;
      }

      const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (!emailPattern.test(email)) {
        formStatus.className = 'form-status error';
        formStatus.style.display = 'block';
        formStatus.textContent = 'Please enter a valid email address.';
        return;
      }

      const originalText = submitBtn.innerHTML;
      submitBtn.innerHTML = '<span>SENDING NOTIFICATION TO NIKHIL...</span>';
      submitBtn.disabled = true;

      try {
        // Send real email notification via FormSubmit AJAX service
        const response = await fetch('https://formsubmit.co/ajax/nikhilcs526@gmail.com', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
          },
          body: JSON.stringify({
            name: name,
            email: email,
            _subject: `New Portfolio Inquiry from ${name} [${subject}]`,
            opportunity: subject,
            message: message,
            _replyto: email,
            _template: 'table',
            _captcha: 'false'
          })
        });

        const result = await response.json();

        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;

        if (response.ok || result.success === "true" || result.success === true) {
          formStatus.className = 'form-status success';
          formStatus.style.display = 'block';
          formStatus.innerHTML = `✓ Thank you, <strong>${name}</strong>! Your message has been sent directly to <strong>nikhilcs526@gmail.com</strong>. Nikhil will reply to <strong>${email}</strong> shortly.`;
          contactForm.reset();
        } else {
          throw new Error(result.message || 'Transmission error');
        }
      } catch (err) {
        // Direct mailto fallback if network or adblocker blocks AJAX
        console.warn('FormSubmit AJAX fallback triggered:', err);
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;

        const mailtoUrl = `mailto:nikhilcs526@gmail.com?subject=${encodeURIComponent('Portfolio Inquiry: ' + subject)}&body=${encodeURIComponent(`Hi Nikhil,\n\nMy name is ${name} (${email}).\n\nProject / Opportunity: ${subject}\n\nMessage:\n${message}`)}`;

        formStatus.className = 'form-status success';
        formStatus.style.display = 'block';
        formStatus.innerHTML = `✓ Ready to send! <a href="${mailtoUrl}" style="color: var(--primary-pink); font-weight: 800; text-decoration: underline;">Click here to confirm & send email to nikhilcs526@gmail.com ↗</a>`;
      }
    });
  }
});
