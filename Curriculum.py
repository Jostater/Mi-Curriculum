<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Carlos Ramírez López · CV</title>
  <!-- Font & icons -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,600;14..32,700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
  <!-- html2pdf para descarga en PDF -->
  <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js" integrity="sha512-GsLlZN/3F2ErC5ifS5QtgpiJtWd43JWSuIgh7mbzZ8zBps+dvLusV+eNQATqgA/HdeKFVgA5v3S/cIrLF7QnIg==" crossorigin="anonymous" referrerpolicy="no-referrer"></script>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: 'Inter', sans-serif;
      background: #f4f7fc;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      padding: 2rem 1.5rem;
      color: #1e293b;
      transition: background 0.3s ease, color 0.3s ease;
    }

    /* Modo oscuro */
    body.dark-mode {
      background: #0f1724;
      color: #e2e8f0;
    }

    body.dark-mode .cv-card {
      background: #1a2332;
      box-shadow: 0 20px 40px -12px rgba(0, 0, 0, 0.6);
    }

    body.dark-mode .cv-header {
      background: #0a1628;
    }

    body.dark-mode .cv-body {
      background: #1a2332;
    }

    body.dark-mode .profile-row {
      border-bottom-color: #2d3a4f;
    }

    body.dark-mode .profile-col .value {
      color: #e8edf4;
    }

    body.dark-mode .specialty-box {
      background: #1f314a;
      border-color: #2f4668;
    }

    body.dark-mode .specialty-box span {
      color: #b6d0f0;
    }

    body.dark-mode .degree-detail {
      background: #1f2a3d;
    }

    body.dark-mode .cloud-section {
      background: #1b2a40;
      border-color: #2f4668;
    }

    body.dark-mode .cloud-text i {
      background: #1f314a;
      color: #7aa9e6;
    }

    body.dark-mode .cloud-action {
      background: #2c4f7a;
    }

    body.dark-mode .profile-col h3 {
      color: #99b0cc;
    }

    body.dark-mode .btn-pdf {
      background: #1f314a;
      color: #b6d0f0;
      border-color: #2f4668;
    }

    body.dark-mode .btn-pdf:hover {
      background: #2f4668;
    }

    body.dark-mode .btn-dark {
      background: #2c4f7a;
      color: white;
    }

    body.dark-mode .btn-dark:hover {
      background: #3a6a9e;
    }

    body.dark-mode .btn-contact {
      background: #1f314a;
      color: #b6d0f0;
      border-color: #2f4668;
    }

    body.dark-mode .btn-contact:hover {
      background: #2f4668;
    }

    body.dark-mode .social-link {
      background: #1f314a;
      color: #b6d0f0;
    }

    body.dark-mode .social-link:hover {
      background: #2f4668;
      color: white;
    }

    body.dark-mode .footer-bar {
      border-top-color: #2d3a4f;
    }

    body.dark-mode .footer-bar span {
      color: #99b0cc;
    }

    body.dark-mode .info-box {
      background: #1f2a3d;
    }

    body.dark-mode .info-box div span {
      color: #b6d0f0;
    }

    body.dark-mode .habilidad-tag {
      background: #1f314a;
      color: #b6d0f0;
    }

    body.dark-mode .experiencia-item {
      border-left-color: #2f4668;
    }

    body.dark-mode .experiencia-item h4 {
      color: #d6e2f0;
    }

    body.dark-mode .experiencia-item p {
      color: #a0b8cc;
    }

    .cv-card {
      max-width: 1000px;
      width: 100%;
      background: white;
      border-radius: 2rem;
      box-shadow: 0 20px 40px -12px rgba(0, 0, 0, 0.15);
      overflow: hidden;
      transition: all 0.3s ease;
    }

    /* Header */
    .cv-header {
      background: #0b2b4a;
      color: white;
      padding: 2rem 2.5rem 1.8rem;
      transition: background 0.3s ease;
    }

    .header-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 1rem;
    }

    .nombre-titulo h1 {
      font-size: 2rem;
      font-weight: 700;
      letter-spacing: -0.02em;
      line-height: 1.2;
    }

    .nombre-titulo .titulo-profesion {
      font-weight: 400;
      font-size: 1rem;
      opacity: 0.8;
      display: block;
      margin-top: 0.2rem;
      letter-spacing: 0.3px;
    }

    .contacto-badge {
      background: rgba(255, 255, 255, 0.12);
      padding: 0.7rem 1.5rem;
      border-radius: 40px;
      backdrop-filter: blur(2px);
      border: 1px solid rgba(255, 255, 255, 0.1);
      text-align: right;
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
    }

    .contacto-badge .contacto-item {
      font-size: 0.85rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
      justify-content: flex-end;
    }

    .contacto-badge .contacto-item i {
      opacity: 0.7;
      width: 1.2rem;
    }

    /* Body */
    .cv-body {
      padding: 2rem 2.5rem 2.8rem;
      background: #ffffff;
      transition: background 0.3s ease;
    }

    /* Perfil profesional */
    .perfil-section {
      margin-bottom: 2rem;
      padding-bottom: 1.5rem;
      border-bottom: 1px solid #e9edf2;
    }

    .perfil-section h3 {
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: #64748b;
      margin-bottom: 0.6rem;
      font-weight: 600;
    }

    .perfil-section p {
      font-size: 0.95rem;
      line-height: 1.7;
      color: #1e293b;
    }

    /* Grid de información */
    .info-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 2rem 3rem;
      margin-bottom: 2rem;
      padding-bottom: 1.5rem;
      border-bottom: 1px solid #e9edf2;
    }

    @media (max-width: 700px) {
      .info-grid {
        grid-template-columns: 1fr;
        gap: 1.5rem;
      }
    }

    .info-col h3 {
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: #64748b;
      margin-bottom: 0.8rem;
      font-weight: 600;
    }

    .info-col ul {
      list-style: none;
      padding: 0;
    }

    .info-col ul li {
      font-size: 0.9rem;
      padding: 0.3rem 0;
      color: #1e293b;
      display: flex;
      align-items: center;
      gap: 0.6rem;
    }

    .info-col ul li i {
      color: #2c6b9e;
      width: 1.2rem;
      font-size: 0.85rem;
    }

    .habilidad-tag {
      display: inline-block;
      background: #f0f6fe;
      padding: 0.25rem 0.9rem;
      border-radius: 30px;
      font-size: 0.8rem;
      font-weight: 500;
      color: #0b2b4a;
      margin: 0.2rem 0.2rem;
      border: 1px solid #dce5ef;
    }

    .habilidad-grupo {
      margin-bottom: 0.5rem;
    }

    .habilidad-grupo strong {
      font-size: 0.85rem;
      color: #2c4c6e;
      display: block;
      margin-bottom: 0.2rem;
    }

    /* Experiencia */
    .experiencia-item {
      margin-bottom: 1.5rem;
      padding-left: 1rem;
      border-left: 3px solid #2c6b9e;
    }

    .experiencia-item h4 {
      font-size: 1rem;
      font-weight: 600;
      color: #0b2b4a;
    }

    .experiencia-item .empresa {
      font-weight: 500;
      color: #2c4c6e;
      font-size: 0.9rem;
    }

    .experiencia-item .fecha {
      font-size: 0.8rem;
      color: #64748b;
      display: block;
      margin: 0.2rem 0 0.4rem;
    }

    .experiencia-item ul {
      list-style: none;
      padding-left: 0;
    }

    .experiencia-item ul li {
      font-size: 0.88rem;
      padding: 0.2rem 0;
      color: #1e293b;
      padding-left: 1.2rem;
      position: relative;
    }

    .experiencia-item ul li::before {
      content: "▹";
      position: absolute;
      left: 0;
      color: #2c6b9e;
    }

    /* Cloud section */
    .cloud-section {
      margin-top: 2rem;
      background: linear-gradient(145deg, #f9fcff, #eef4fa);
      border-radius: 1.8rem;
      padding: 1.8rem 2rem;
      border: 1px solid #dce5ef;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      transition: all 0.3s ease;
    }

    .cloud-text {
      display: flex;
      align-items: center;
      gap: 1rem;
      flex-wrap: wrap;
    }

    .cloud-text i {
      font-size: 2.2rem;
      color: #1f6390;
      background: white;
      padding: 0.6rem;
      border-radius: 60px;
      box-shadow: 0 4px 8px rgba(0,20,40,0.06);
      transition: all 0.3s ease;
    }

    .cloud-text .title {
      font-weight: 700;
      font-size: 1.3rem;
      letter-spacing: -0.3px;
      color: #0b2b4a;
    }

    .cloud-text .sub {
      font-size: 0.9rem;
      color: #2d4c6e;
      transition: color 0.3s ease;
    }

    .cloud-action {
      background: #0b2b4a;
      color: white;
      border: none;
      padding: 0.7rem 1.8rem;
      border-radius: 60px;
      font-weight: 600;
      font-size: 0.95rem;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      cursor: default;
      box-shadow: 0 6px 14px rgba(11, 43, 74, 0.2);
      transition: all 0.3s ease;
    }

    /* Botones */
    .btn-group {
      display: flex;
      flex-wrap: wrap;
      gap: 0.8rem;
      margin-top: 1.5rem;
      justify-content: flex-start;
    }

    .btn-pdf, .btn-dark, .btn-contact {
      padding: 0.7rem 1.5rem;
      border-radius: 60px;
      font-weight: 600;
      font-size: 0.9rem;
      border: 2px solid #dce5ef;
      background: white;
      color: #0b2b4a;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.6rem;
      transition: all 0.25s ease;
      text-decoration: none;
      font-family: 'Inter', sans-serif;
    }

    .btn-pdf:hover {
      background: #0b2b4a;
      color: white;
      border-color: #0b2b4a;
      transform: translateY(-2px);
      box-shadow: 0 6px 14px rgba(11, 43, 74, 0.2);
    }

    .btn-dark {
      background: #0b2b4a;
      color: white;
      border-color: #0b2b4a;
    }

    .btn-dark:hover {
      background: #1a3f66;
      border-color: #1a3f66;
      transform: translateY(-2px);
      box-shadow: 0 6px 14px rgba(11, 43, 74, 0.25);
    }

    .btn-contact {
      background: #e8f0fe;
      border-color: #b6cce6;
      color: #0b2b4a;
    }

    .btn-contact:hover {
      background: #0b2b4a;
      color: white;
      border-color: #0b2b4a;
      transform: translateY(-2px);
    }

    .btn-contact i {
      color: #1e5a8a;
    }

    .btn-contact:hover i {
      color: white;
    }

    /* Redes sociales */
    .social-links {
      display: flex;
      gap: 0.8rem;
      flex-wrap: wrap;
      margin-top: 0.5rem;
    }

    .social-link {
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.5rem 1.2rem;
      border-radius: 60px;
      background: #f0f6fe;
      color: #0b2b4a;
      text-decoration: none;
      font-weight: 500;
      font-size: 0.85rem;
      border: 1px solid #dce5ef;
      transition: all 0.25s ease;
      font-family: 'Inter', sans-serif;
    }

    .social-link i {
      font-size: 1.1rem;
    }

    .social-link:hover {
      background: #0b2b4a;
      color: white;
      border-color: #0b2b4a;
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(11, 43, 74, 0.2);
    }

    .footer-bar {
      margin-top: 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.8rem;
      border-top: 1px solid #e2e8f0;
      padding-top: 1.2rem;
      flex-wrap: wrap;
      transition: border-color 0.3s ease;
    }

    .footer-bar span {
      font-size: 0.8rem;
      color: #5b7189;
      transition: color 0.3s ease;
    }

    /* Para ocultar botones al imprimir/PDF */
    @media print {
      .btn-group, .social-links, .btn-dark, .btn-pdf, .btn-contact {
        display: none !important;
      }
      .cv-card {
        box-shadow: none;
        border-radius: 0;
      }
      body {
        padding: 0;
        background: white;
      }
      .cv-header {
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
        background: #0b2b4a !important;
      }
      .cloud-section {
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
      .habilidad-tag {
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
      .experiencia-item {
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
    }

    @media (max-width: 700px) {
      .cv-header { padding: 1.5rem; }
      .cv-body { padding: 1.5rem; }
      .header-row { flex-direction: column; }
      .contacto-badge { text-align: left; width: 100%; }
      .contacto-badge .contacto-item { justify-content: flex-start; }
      .cloud-section { flex-direction: column; align-items: flex-start; gap: 1.2rem; }
      .btn-group { flex-direction: column; width: 100%; }
      .btn-pdf, .btn-dark, .btn-contact { width: 100%; justify-content: center; }
      .social-links { width: 100%; }
      .social-link { flex: 1; justify-content: center; }
      .footer-bar { flex-direction: column; text-align: center; }
    }
  </style>
</head>
<body>

<div class="cv-card" id="cv-content">
  <!-- HEADER -->
  <header class="cv-header">
    <div class="header-row">
      <div class="nombre-titulo">
        <h1>CARLOS RAMÍREZ LÓPEZ</h1>
        <span class="titulo-profesion">Desarrollador Full-Stack Senior</span>
      </div>
      <div class="contacto-badge">
        <div class="contacto-item"><i class="fas fa-phone"></i> +34 612 345 678</div>
        <div class="contacto-item"><i class="fas fa-envelope"></i> carlos.ramirez@email.com</div>
        <div class="contacto-item"><i class="fas fa-map-marker-alt"></i> Madrid, España</div>
      </div>
    </div>
  </header>

  <!-- BODY -->
  <div class="cv-body">

    <!-- Perfil Profesional -->
    <div class="perfil-section">
      <h3><i class="fas fa-user-circle"></i> Perfil Profesional</h3>
      <p>Ingeniero de software con más de 5 años de experiencia en desarrollo web full-stack. Experto en JavaScript, React y Node.js, con buen manejo de bases de datos relacionales y no relacionales. Familiarizado con metodologías ágiles como Scrum. Destacado por crear soluciones digitales modernas, funcionales y escalables, siempre enfocado en el rendimiento y la experiencia del usuario.</p>
    </div>

    <!-- Educación y Habilidades -->
    <div class="info-grid">
      <!-- Educación -->
      <div class="info-col">
        <h3><i class="fas fa-graduation-cap"></i> Educación</h3>
        <ul>
          <li><i class="fas fa-certificate"></i> <strong>Máster en Ciencia de Datos</strong><br>Universidad de Barcelona · 2021</li>
          <li><i class="fas fa-certificate"></i> <strong>Grado en Ingeniería Informática</strong><br>Universidad Politécnica de Madrid · 2018</li>
        </ul>
      </div>

      <!-- Habilidades Técnicas -->
      <div class="info-col">
        <h3><i class="fas fa-code"></i> Habilidades Técnicas</h3>
        <div class="habilidad-grupo">
          <strong>Lenguajes</strong>
          <span class="habilidad-tag">JavaScript</span>
          <span class="habilidad-tag">Python</span>
          <span class="habilidad-tag">SQL</span>
        </div>
        <div class="habilidad-grupo">
          <strong>Frameworks</strong>
          <span class="habilidad-tag">React</span>
          <span class="habilidad-tag">Express.js</span>
          <span class="habilidad-tag">Node.js</span>
        </div>
        <div class="habilidad-grupo">
          <strong>Bases de datos</strong>
          <span class="habilidad-tag">MongoDB</span>
          <span class="habilidad-tag">MySQL</span>
        </div>
        <div class="habilidad-grupo">
          <strong>Herramientas</strong>
          <span class="habilidad-tag">Git</span>
          <span class="habilidad-tag">Docker</span>
          <span class="habilidad-tag">Figma</span>
        </div>
        <div class="habilidad-grupo">
          <strong>Metodologías</strong>
          <span class="habilidad-tag">Scrum</span>
          <span class="habilidad-tag">Kanban</span>
        </div>
      </div>
    </div>

    <!-- Experiencia Laboral -->
    <div style="margin-bottom: 2rem;">
      <h3 style="font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.8px; color: #64748b; margin-bottom: 1rem; font-weight: 600;">
        <i class="fas fa-briefcase"></i> Experiencia Laboral
      </h3>

      <div class="experiencia-item">
        <h4>Desarrollador Full-Stack</h4>
        <span class="empresa">TechSolutions S.A. – Madrid, España</span>
        <span class="fecha">Enero 2021 – Actualidad</span>
        <ul>
          <li>Desarrollé aplicaciones web responsivas utilizando React, Node.js y MongoDB.</li>
          <li>Implementé APIs RESTful para integración con servicios externos.</li>
          <li>Colaboré con equipos de diseño y QA bajo metodología Scrum.</li>
        </ul>
      </div>

      <div class="experiencia-item">
        <h4>Desarrollador Front-End Junior</h4>
        <span class="empresa">InnovApp – Barcelona, España</span>
        <span class="fecha">Julio 2018 – Diciembre 2020</span>
        <ul>
          <li>Diseñé interfaces modernas y accesibles con HTML5, CSS3 y JavaScript.</li>
          <li>Optimicé el rendimiento de páginas web, logrando una mejora del 30% en tiempos de carga.</li>
          <li>Participé en revisiones de código y documentación técnica.</li>
        </ul>
      </div>

      <div class="experiencia-item">
        <h4>Prácticas como Desarrollador Web</h4>
        <span class="empresa">NetVision Technologies – Valencia, España</span>
        <span class="fecha">Febrero 2018 – Junio 2018</span>
        <ul>
          <li>Apoyé en el desarrollo de módulos front-end con Bootstrap y jQuery.</li>
          <li>Realicé pruebas funcionales y corrección de errores.</li>
          <li>Documenté procesos para el equipo de desarrollo.</li>
        </ul>
      </div>
    </div>

    <!-- Cloud section -->
    <div class="cloud-section">
      <div class="cloud-text">
        <i class="fas fa-cloud"></i>
        <div>
          <div class="title">CÓMPUTO EN LA NUBE</div>
          <div class="sub">Especialidad · Infraestructura, servicios y despliegue</div>
        </div>
      </div>
      <div class="cloud-action">
        <i class="fas fa-upload"></i> Subir a la nube
        <i class="fas fa-arrow-right" style="font-size: 0.8rem; opacity: 0.7;"></i>
      </div>
    </div>

    <!-- Botones de acción -->
    <div class="btn-group">
      <button class="btn-pdf" onclick="descargarPDF()">
        <i class="fas fa-file-pdf"></i> Descargar PDF
      </button>
      <button class="btn-dark" onclick="toggleDarkMode()">
        <i class="fas fa-moon"></i> <span id="darkModeText">Modo oscuro</span>
      </button>
      <a href="mailto:carlos.ramirez@email.com?subject=Contacto%20desde%20CV" class="btn-contact">
        <i class="fas fa-envelope"></i> Contactar
      </a>
    </div>

    <!-- Redes sociales -->
    <div style="margin-top: 1.2rem;">
      <h3 style="font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.8px; color: #64748b; margin-bottom: 0.6rem; font-weight: 600;">
        <i class="fas fa-share-alt"></i> Redes sociales
      </h3>
      <div class="social-links">
        <a href="#" class="social-link" target="_blank"><i class="fab fa-linkedin-in"></i> LinkedIn</a>
        <a href="#" class="social-link" target="_blank"><i class="fab fa-github"></i> GitHub</a>
        <a href="#" class="social-link" target="_blank"><i class="fab fa-twitter"></i> Twitter</a>
        <a href="#" class="social-link" target="_blank"><i class="fab fa-dev"></i> Portfolio</a>
      </div>
    </div>

    <div class="footer-bar">
      <span><i class="far fa-file-alt"></i> CV · CARLOS RAMÍREZ LÓPEZ</span>
      <span style="display: flex; gap: 0.3rem; align-items: center; background: #eef3f9; padding: 0.2rem 1rem; border-radius: 40px;">
        <i class="fas fa-check-circle" style="color: #1f6d43;"></i>
        <span style="font-weight: 500; font-size: 0.8rem;">Listo para nube</span>
      </span>
    </div>

  </div>
</div>

<script>
  // Modo oscuro
  function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    const text = document.getElementById('darkModeText');
    if (document.body.classList.contains('dark-mode')) {
      text.textContent = 'Modo claro';
    } else {
      text.textContent = 'Modo oscuro';
    }
  }

  // Descargar PDF con html2pdf
  function descargarPDF() {
    const element = document.getElementById('cv-content');
    const opt = {
      margin:       0.4,
      filename:     'CV_Carlos_Ramirez_Lopez.pdf',
      image:        { type: 'jpeg', quality: 0.98 },
      html2canvas:  { scale: 2, letterRendering: true, useCORS: true },
      jsPDF:        { unit: 'in', format: 'a4', orientation: 'portrait' }
    };
    html2pdf().set(opt).from(element).save();
  }
</script>

</body>
</html>
