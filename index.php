<?php
// CV de Josué Pacheco Perea en PHP listo para hosting en la nube

// Variables de información personal
$nombre = "Josué Pacheco Perea";
$puesto = "Desarrollador Junior / Full-Stack";
$telefono = "228 365 9549";
$correo = "Pereajosue@outlook.com";
$ubicacion = "Coatepec, Veracruz";

// Ruta de la imagen (puedes subir la foto junto al archivo index.php con este mismo nombre)
$foto_nombre = "Captura de pantalla 2026-07-08 011124.png";
// Si la foto no existe localmente o en el server, se puede usar un placeholder o revisar si existe
$ruta_foto = file_exists($foto_nombre) ? $foto_nombre : "";
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CV - <?php echo $nombre; ?></title>
    <!-- Librería externa obligatoria para la conversión y descarga de la tarjeta del CV como imagen sin fallos -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
    <style>
        :root {
            --primary-color: #1e293b;
            --secondary-color: #3b82f6;
            --text-main: #334155;
            --text-light: #64748b;
            --bg-color: #f8fafc;
            --card-bg: #ffffff;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 40px 20px;
        }

        .controls {
            margin-bottom: 25px;
            display: flex;
            gap: 15px;
        }

        .btn-download {
            background-color: var(--secondary-color);
            color: white;
            border: none;
            padding: 12px 24px;
            font-size: 16px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.3);
            transition: all 0.2s ease;
        }

        .btn-download:hover {
            background-color: #2563eb;
            transform: translateY(-1px);
            box-shadow: 0 6px 8px -1px rgba(59, 130, 246, 0.4);
        }

        .cv-container {
            width: 210mm;
            min-height: 297mm;
            background-color: var(--card-bg);
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1);
            display: grid;
            grid-template-columns: 280px 1fr;
            position: relative;
        }

        .cv-sidebar {
            background-color: #0f172a;
            color: #f8fafc;
            padding: 40px 30px;
            display: flex;
            flex-direction: column;
            gap: 35px;
        }

        .profile-photo-container {
            width: 100%;
            display: flex;
            justify-content: center;
            margin-bottom: 10px;
        }

        .profile-photo {
            width: 160px;
            height: 160px;
            border-radius: 50%;
            object-fit: cover;
            border: 4px solid var(--secondary-color);
            background-color: #e2e8f0;
        }

        .sidebar-section-title {
            font-size: 16px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: var(--secondary-color);
            border-bottom: 2px solid #334155;
            padding-bottom: 8px;
            margin-bottom: 15px;
            font-weight: 700;
        }

        .contact-list {
            list-style: none;
            display: flex;
            flex-direction: column;
            gap: 12px;
            font-size: 14px;
        }

        .contact-list li {
            word-break: break-word;
            color: #cbd5e1;
        }

        .contact-list strong {
            color: #fff;
            display: block;
            margin-bottom: 2px;
        }

        .skill-group {
            margin-bottom: 15px;
        }

        .skill-group h4 {
            font-size: 13px;
            color: #94a3b8;
            margin-bottom: 6px;
            text-transform: uppercase;
        }

        .skill-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
        }

        .tag {
            background-color: #1e293b;
            color: #e2e8f0;
            padding: 4px 10px;
            font-size: 13px;
            border-radius: 4px;
            border: 1px solid #334155;
        }

        .lang-item {
            margin-bottom: 12px;
        }

        .lang-name {
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            margin-bottom: 5px;
            color: #e2e8f0;
        }

        .progress-bar {
            width: 100%;
            height: 6px;
            background-color: #334155;
            border-radius: 3px;
            overflow: hidden;
        }

        .progress {
            height: 100%;
            background-color: var(--secondary-color);
        }

        .cv-main {
            padding: 50px 40px;
            display: flex;
            flex-direction: column;
            gap: 35px;
        }

        .header-title {
            border-bottom: 3px solid var(--secondary-color);
            padding-bottom: 20px;
        }

        .header-title h1 {
            font-size: 36px;
            color: var(--primary-color);
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .header-title h2 {
            font-size: 18px;
            color: var(--secondary-color);
            font-weight: 600;
            margin-top: 5px;
            text-transform: uppercase;
            letter-spacing: 2px;
        }

        .main-section-title {
            font-size: 20px;
            color: var(--primary-color);
            font-weight: 700;
            position: relative;
            margin-bottom: 20px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            display: flex;
            align-items: center;
        }

        .main-section-title::after {
            content: '';
            flex-grow: 1;
            margin-left: 15px;
            height: 2px;
            background-color: #e2e8f0;
        }

        .profile-desc {
            font-size: 15px;
            line-height: 1.6;
            color: var(--text-main);
            text-align: justify;
        }

        .timeline {
            display: flex;
            flex-direction: column;
            gap: 25px;
        }

        .timeline-item {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }

        .timeline-header {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
        }

        .job-title {
            font-size: 16px;
            font-weight: 700;
            color: var(--primary-color);
        }

        .company-date {
            font-size: 14px;
            color: var(--secondary-color);
            font-weight: 600;
        }

        .timeline-body {
            list-style-type: square;
            margin-left: 20px;
            font-size: 14.5px;
            line-height: 1.5;
            color: var(--text-main);
            display: flex;
            flex-direction: column;
            gap: 5px;
        }

        .education-list {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }

        .edu-item {
            background-color: #f8fafc;
            padding: 15px;
            border-radius: 6px;
            border-left: 4px solid var(--secondary-color);
        }

        .edu-title {
            font-size: 15px;
            font-weight: 700;
            color: var(--primary-color);
        }

        .edu-inst {
            font-size: 13.5px;
            color: var(--text-light);
            margin-top: 3px;
        }
    </style>
</head>
<body>

    <!-- Botón de Control Superior -->
    <div class="controls">
        <button class="btn-download" onclick="downloadCVImage()">Descargar como Imagen (PNG)</button>
    </div>

    <!-- Estructura Dinámica del Currículum -->
    <div class="cv-container" id="cv-card">
        
        <!-- Sidebar Izquierdo -->
        <aside class="cv-sidebar">
            
            <div class="profile-photo-container">
                <!-- En PHP la foto se busca de manera relativa en el servidor -->
                <?php if (!empty($ruta_foto)): ?>
                    <img src="<?php echo $ruta_foto; ?>" alt="<?php echo $nombre; ?>" class="profile-photo">
                <?php else: ?>
                    <!-- Fallback por si la foto no está subida en el servidor aún -->
                    <img src="Captura de pantalla 2026-07-08 011124.png" alt="<?php echo $nombre; ?>" class="profile-photo" onerror="this.src='https://via.placeholder.com/160'">
                <?php endif; ?>
            </div>

            <div>
                <h3 class="sidebar-section-title">Contacto</h3>
                <ul class="contact-list">
                    <li>
                        <strong>Teléfono</strong>
                        <?php echo $telefono; ?>
                    </li>
                    <li>
                        <strong>Correo Electrónico</strong>
                        <?php echo $correo; ?>
                    </li>
                    <li>
                        <strong>Ubicación</strong>
                        <?php echo $ubicacion; ?>
                    </li>
                </ul>
            </div>

            <div>
                <h3 class="sidebar-section-title">Habilidades</h3>
                
                <div class="skill-group">
                    <h4>Lenguajes</h4>
                    <div class="skill-tags">
                        <span class="tag">Java</span>
                        <span class="tag">HTML</span>
                        <span class="tag">C++</span>
                        <span class="tag">Python</span>
                        <span class="tag">SQL</span>
                    </div>
                </div>

                <div class="skill-group">
                    <h4>Frameworks</h4>
                    <div class="skill-tags">
                        <span class="tag">React</span>
                        <span class="tag">Node.js</span>
                    </div>
                </div>

                <div class="skill-group">
                    <h4>Bases de Datos</h4>
                    <div class="skill-tags">
                        <span class="tag">MySQL</span>
                        <span class="tag">PostgreSQL</span>
                        <span class="tag">Azure SQL</span>
                    </div>
                </div>

                <div class="skill-group">
                    <h4>Herramientas</h4>
                    <div class="skill-tags">
                        <span class="tag">Git</span>
                    </div>
                </div>
            </div>

            <div>
                <h3 class="sidebar-section-title">Idiomas</h3>
                <div class="lang-item">
                    <div class="lang-name">
                        <span>Inglés</span>
                        <span>60%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress" style="width: 60%;"></div>
                    </div>
                </div>
                <div class="lang-item">
                    <div class="lang-name">
                        <span>Italiano</span>
                        <span>50%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress" style="width: 50%;"></div>
                    </div>
                </div>
            </div>

        </aside>

        <!-- Contenido Principal Derecho -->
        <main class="cv-main">
            
            <div class="header-title">
                <h1><?php echo $nombre; ?></h1>
                <h2><?php echo $puesto; ?></h2>
            </div>

            <section>
                <h3 class="main-section-title">Perfil Profesional</h3>
                <p class="profile-desc">
                    Ingeniero en Sistemas Computacionales con más de 4 años de experiencia en el desarrollo, implementación y documentación de aplicaciones web y móviles. Experto en JavaScript y Node.js, con un excelente manejo de bases de datos relacionales y no relacionales. Destacado por crear soluciones digitales modernas, funcionales y escalables, siempre enfocado en optimizar el rendimiento y enriquecer la experiencia del usuario.
                </p>
            </section>

            <section>
                <h3 class="main-section-title">Experiencia Laboral</h3>
                <div class="timeline">
                    
                    <div class="timeline-item">
                        <div class="timeline-header">
                            <span class="job-title">Desarrollador Full-Stack (Frontend & Backend)</span>
                            <span class="company-date">2022 — Presente</span>
                        </div>
                        <ul class="timeline-body">
                            <li>Desarrollo de aplicaciones web responsivas e interactivas utilizando Node.js, Python y estructuras SQL.</li>
                            <li>Diseño e implementación de APIs RESTful robustas para la integración ágil de servicios externos.</li>
                            <li>Diseño y despliegue del sistema web para el Kardex Institucional utilizando el ecosistema de Node.js.</li>
                            <li>Modelado e implementación de la Base de Datos para el OPLE mediante arquitecturas PHP y MySQL.</li>
                            <li>Colaboración estrecha con equipos de diseño UX/UI para asegurar interfaces intuitivas y de alto rendimiento.</li>
                        </ul>
                    </div>

                    <div class="timeline-item">
                        <div class="timeline-header">
                            <span class="job-title">Prácticas como Desarrollador Web</span>
                            <span class="company-date">Mayo 2025 — Julio 2025</span>
                        </div>
                        <p style="font-size: 14px; font-weight: 600; color: var(--text-light); margin-bottom: 2px;">Comité Directivo PAN — Xalapa, Ver.</p>
                        <ul class="timeline-body">
                            <li>Apoyo clave en la creación y maquetación de un módulo frontend integrado con Node.js, MySQL, Java y Git.</li>
                            <li>Ejecución de pruebas funcionales exhaustivas y optimización de código mediante la corrección activa de errores.</li>
                            <li>Documentación técnica de procesos internos para el equipo e ingeniería del manual de usuario final.</li>
                        </ul>
                    </div>

                </div>
            </section>

            <section>
                <h3 class="main-section-title">Educación y Títulos</h3>
                <div class="education-list">
                    
                    <div class="edu-item">
                        <div class="edu-title">Ing. en Sistemas Computacionales</div>
                        <div class="edu-inst">Instituto Tecnológico Superior de Xalapa (ITSX) | 2021 — Presente</div>
                    </div>

                    <div class="edu-item">
                        <div class="edu-title">Grado en Cómputo en la Nube</div>
                        <div class="edu-inst">Especialización / Formación Complementaria</div>
                    </div>

                    <div class="edu-item">
                        <div class="edu-title">Lic. en Derecho Cibernético</div>
                        <div class="edu-inst">Estudios Complementarios de Regulación Digital</div>
                    </div>

                    <div class="edu-item">
                        <div class="edu-title">Lic. en Contaduría</div>
                        <div class="edu-inst">Formación Profesional Interdisciplinaria</div>
                    </div>

                </div>
            </section>

        </main>

    </div>

    <!-- Script de descarga en Imagen -->
    <script>
        function downloadCVImage() {
            const element = document.getElementById('cv-card');
            
            const options = {
                scale: 2,
                useCORS: true,
                allowTaint: true,
                backgroundColor: '#ffffff'
            };

            html2canvas(element, options).then(canvas => {
                const image = canvas.toDataURL('image/png');
                const link = document.createElement('a');
                link.download = 'CV_Josue_Pacheco_Perea.png';
                link.href = image;
                link.click();
            }).catch(error => {
                console.error('Error al generar la imagen:', error);
                alert('Error al procesar la imagen de tu CV en el servidor de la nube.');
            });
        }
    </script>
</body>
</html>
