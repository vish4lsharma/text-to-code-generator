import re

def generate_code_from_text(input_text):
    """
    Generate HTML, CSS, and JS code based on specific input text analysis
    """
    text_lower = input_text.lower()
    
    # Extract company/project name
    company_name = extract_company_name(input_text)
    
    # Analyze requirements
    has_navbar = any(word in text_lower for word in ['navigation', 'navbar', 'nav', 'menu', 'header'])
    has_hero = any(word in text_lower for word in ['hero', 'banner', 'landing', 'tagline', 'slogan'])
    has_contact_form = any(word in text_lower for word in ['contact form', 'contact', 'form', 'inquiry'])
    has_features = any(word in text_lower for word in ['features', 'services', 'benefits', 'offerings'])
    has_testimonials = any(word in text_lower for word in ['testimonials', 'reviews', 'feedback'])
    has_pricing = any(word in text_lower for word in ['pricing', 'plans', 'packages', 'cost'])
    has_gallery = any(word in text_lower for word in ['gallery', 'portfolio', 'images', 'photos'])
    
    # Extract color scheme
    color_scheme = extract_color_scheme(input_text)
    
    # Extract navigation items
    nav_items = extract_nav_items(input_text)
    
    # Extract tagline/slogan
    tagline = extract_tagline(input_text)
    
    # Generate appropriate HTML
    html_code = generate_html(input_text, company_name, has_navbar, has_hero, has_contact_form, 
                             has_features, has_testimonials, has_pricing, has_gallery, 
                             nav_items, tagline)
    
    # Generate appropriate CSS
    css_code = generate_css(color_scheme, has_navbar, has_hero, has_contact_form, has_features)
    
    # Generate appropriate JS
    js_code = generate_js(has_contact_form, has_navbar, has_gallery)
    
    return {
        'html': html_code,
        'css': css_code,
        'js': js_code
    }

def extract_company_name(text):
    """Extract company name from text"""
    # Look for quotes or specific patterns
    patterns = [
        r'"([^"]*)"',  # Text in quotes
        r"'([^']*)'",  # Text in single quotes
        r'called "([^"]*)"',
        r'called ([A-Z][A-Za-z\s&]+?)(?:\s|$|\.)',
        r'for ([A-Z][A-Za-z\s&]+?)(?:\s(?:with|website|page)|$)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            name = match.group(1).strip()
            if len(name) > 2 and len(name) < 50:
                return name
    
    return "Your Company"

def extract_color_scheme(text):
    """Extract color scheme from text"""
    color_map = {
        'blue': {'primary': '#3b82f6', 'secondary': '#1e40af', 'accent': '#dbeafe'},
        'red': {'primary': '#ef4444', 'secondary': '#dc2626', 'accent': '#fecaca'},
        'green': {'primary': '#10b981', 'secondary': '#059669', 'accent': '#d1fae5'},
        'purple': {'primary': '#8b5cf6', 'secondary': '#7c3aed', 'accent': '#e9d5ff'},
        'orange': {'primary': '#f97316', 'secondary': '#ea580c', 'accent': '#fed7aa'},
        'pink': {'primary': '#ec4899', 'secondary': '#db2777', 'accent': '#fce7f3'},
        'dark': {'primary': '#1f2937', 'secondary': '#111827', 'accent': '#f3f4f6'},
        'gold': {'primary': '#f59e0b', 'secondary': '#d97706', 'accent': '#fef3c7'}
    }
    
    text_lower = text.lower()
    for color, scheme in color_map.items():
        if color in text_lower:
            return scheme
    
    # Default blue scheme
    return color_map['blue']

def extract_nav_items(text):
    """Extract navigation items from text"""
    default_nav = ['Home', 'About', 'Services', 'Contact']
    
    # Look for specific nav items mentioned
    nav_pattern = r'(?:navigation|nav|menu).*?(?:with|including)\s*([^.]+)'
    match = re.search(nav_pattern, text.lower())
    
    if match:
        nav_text = match.group(1)
        items = []
        for item in nav_text.split(','):
            item = item.strip().replace(' and ', ',').replace(' links', '')
            if item and len(item) < 20:
                items.append(item.title())
        if items:
            return items[:6]  # Max 6 nav items
    
    return default_nav

def extract_tagline(text):
    """Extract tagline or slogan from text"""
    patterns = [
        r'tagline "([^"]*)"',
        r"tagline '([^']*)'",
        r'slogan "([^"]*)"',
        r'"([^"]*)".*tagline'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1)
    
    return "Welcome to Our Company"

def generate_html(text, company_name, has_navbar, has_hero, has_contact_form, 
                 has_features, has_testimonials, has_pricing, has_gallery, nav_items, tagline):
    """Generate HTML based on requirements"""
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{company_name}</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body>'''

    # Navigation Bar
    if has_navbar:
        html += f'''
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">
                <h2>{company_name}</h2>
            </div>
            <ul class="nav-menu">'''
        for item in nav_items:
            html += f'<li class="nav-item"><a href="#{item.lower()}" class="nav-link">{item}</a></li>'
        html += '''
            </ul>
            <div class="nav-toggle" id="mobile-menu">
                <span class="bar"></span>
                <span class="bar"></span>
                <span class="bar"></span>
            </div>
        </div>
    </nav>'''

    # Hero Section
    if has_hero:
        html += f'''
    <section class="hero" id="home">
        <div class="hero-container">
            <h1 class="hero-title">{tagline}</h1>
            <p class="hero-subtitle">Discover excellence with {company_name}. We deliver innovative solutions tailored to your needs.</p>
            <div class="hero-buttons">
                <button class="btn btn-primary">Get Started</button>
                <button class="btn btn-secondary">Learn More</button>
            </div>
        </div>
    </section>'''

    # Features Section
    if has_features:
        html += f'''
    <section class="features" id="services">
        <div class="container">
            <h2 class="section-title">Our Services</h2>
            <div class="features-grid">
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-rocket"></i></div>
                    <h3>Innovation</h3>
                    <p>Cutting-edge solutions that drive your business forward with the latest technology trends.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-shield-alt"></i></div>
                    <h3>Reliability</h3>
                    <p>Dependable services you can trust, backed by years of experience and proven results.</p>
                </div>
                <div class="feature-card">
                    <div class="feature-icon"><i class="fas fa-headset"></i></div>
                    <h3>Support</h3>
                    <p>24/7 customer support to ensure your success every step of the way.</p>
                </div>
            </div>
        </div>
    </section>'''

    # About Section
    html += f'''
    <section class="about" id="about">
        <div class="container">
            <h2 class="section-title">About {company_name}</h2>
            <div class="about-content">
                <p>We are a forward-thinking company dedicated to delivering exceptional results. Our team combines creativity, technical expertise, and industry knowledge to help businesses thrive in today's competitive landscape.</p>
                <div class="stats">
                    <div class="stat">
                        <h3>500+</h3>
                        <p>Happy Clients</p>
                    </div>
                    <div class="stat">
                        <h3>1000+</h3>
                        <p>Projects Completed</p>
                    </div>
                    <div class="stat">
                        <h3>50+</h3>
                        <p>Team Members</p>
                    </div>
                </div>
            </div>
        </div>
    </section>'''

    # Contact Form
    if has_contact_form:
        html += '''
    <section class="contact" id="contact">
        <div class="container">
            <h2 class="section-title">Get In Touch</h2>
            <div class="contact-content">
                <div class="contact-info">
                    <div class="contact-item">
                        <i class="fas fa-map-marker-alt"></i>
                        <div>
                            <h4>Address</h4>
                            <p>123 Business Street, Suite 100<br>City, State 12345</p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fas fa-phone"></i>
                        <div>
                            <h4>Phone</h4>
                            <p>+1 (555) 123-4567</p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fas fa-envelope"></i>
                        <div>
                            <h4>Email</h4>
                            <p>info@company.com</p>
                        </div>
                    </div>
                </div>
                <form class="contact-form" id="contactForm">
                    <div class="form-row">
                        <div class="form-group">
                            <input type="text" name="name" placeholder="Your Name" required>
                        </div>
                        <div class="form-group">
                            <input type="email" name="email" placeholder="Your Email" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <input type="text" name="subject" placeholder="Subject" required>
                    </div>
                    <div class="form-group">
                        <textarea name="message" placeholder="Your Message" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Send Message</button>
                </form>
            </div>
        </div>
    </section>'''

    # Footer
    html += f'''
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>{company_name}</h3>
                    <p>Building the future, one innovation at a time.</p>
                    <div class="social-links">
                        <a href="#"><i class="fab fa-facebook-f"></i></a>
                        <a href="#"><i class="fab fa-twitter"></i></a>
                        <a href="#"><i class="fab fa-linkedin-in"></i></a>
                        <a href="#"><i class="fab fa-instagram"></i></a>
                    </div>
                </div>
                <div class="footer-section">
                    <h4>Quick Links</h4>
                    <ul>'''
    for item in nav_items:
        html += f'<li><a href="#{item.lower()}">{item}</a></li>'
    html += '''
                    </ul>
                </div>
                <div class="footer-section">
                    <h4>Contact Info</h4>
                    <p><i class="fas fa-map-marker-alt"></i> 123 Business Street</p>
                    <p><i class="fas fa-phone"></i> +1 (555) 123-4567</p>
                    <p><i class="fas fa-envelope"></i> info@company.com</p>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 {company_name}. All rights reserved.</p>
            </div>
        </div>
    </footer>
    <script src="script.js"></script>
</body>
</html>'''

    return html

def generate_css(color_scheme, has_navbar, has_hero, has_contact_form, has_features):
    """Generate CSS based on color scheme and features"""
    
    primary = color_scheme['primary']
    secondary = color_scheme['secondary']
    accent = color_scheme['accent']
    
    css = f'''/* Reset and Base Styles */
* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
    background-color: #ffffff;
}}

.container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}}

/* Navigation Styles */
.navbar {{
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    position: fixed;
    top: 0;
    width: 100%;
    z-index: 1000;
    padding: 1rem 0;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
}}

.nav-container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.nav-logo h2 {{
    color: {primary};
    font-size: 1.8rem;
    font-weight: bold;
}}

.nav-menu {{
    display: flex;
    list-style: none;
    gap: 2rem;
}}

.nav-link {{
    text-decoration: none;
    color: #333;
    font-weight: 500;
    transition: color 0.3s ease;
    position: relative;
}}

.nav-link:hover {{
    color: {primary};
}}

.nav-link::after {{
    content: '';
    position: absolute;
    bottom: -5px;
    left: 0;
    width: 0;
    height: 2px;
    background: {primary};
    transition: width 0.3s ease;
}}

.nav-link:hover::after {{
    width: 100%;
}}

/* Hero Section */
.hero {{
    background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);
    color: white;
    padding: 150px 0 100px;
    text-align: center;
    position: relative;
    overflow: hidden;
}}

.hero::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" fill="white" opacity="0.1"><polygon points="1000,100 1000,0 0,100"/></svg>') no-repeat center bottom;
    background-size: cover;
}}

.hero-container {{
    position: relative;
    z-index: 2;
}}

.hero-title {{
    font-size: 3.5rem;
    font-weight: bold;
    margin-bottom: 1.5rem;
    animation: fadeInUp 1s ease;
}}

.hero-subtitle {{
    font-size: 1.3rem;
    margin-bottom: 2.5rem;
    opacity: 0.9;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
    animation: fadeInUp 1s ease 0.2s both;
}}

.hero-buttons {{
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
    animation: fadeInUp 1s ease 0.4s both;
}}

/* Buttons */
.btn {{
    padding: 14px 28px;
    border: none;
    border-radius: 50px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    text-decoration: none;
    display: inline-block;
    position: relative;
    overflow: hidden;
}}

.btn-primary {{
    background: white;
    color: {primary};
}}

.btn-primary:hover {{
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(255, 255, 255, 0.3);
}}

.btn-secondary {{
    background: transparent;
    color: white;
    border: 2px solid white;
}}

.btn-secondary:hover {{
    background: white;
    color: {primary};
    transform: translateY(-2px);
}}

/* Sections */
.section-title {{
    text-align: center;
    font-size: 2.5rem;
    margin-bottom: 3rem;
    color: #2c3e50;
    position: relative;
}}

.section-title::after {{
    content: '';
    position: absolute;
    bottom: -10px;
    left: 50%;
    transform: translateX(-50%);
    width: 80px;
    height: 3px;
    background: {primary};
}}

/* Features Section */
.features {{
    padding: 100px 0;
    background: #f8fafc;
}}

.features-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
    margin-top: 3rem;
}}

.feature-card {{
    background: white;
    padding: 3rem 2rem;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 5px 25px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    border-top: 4px solid {primary};
}}

.feature-card:hover {{
    transform: translateY(-10px);
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
}}

.feature-icon {{
    font-size: 3rem;
    color: {primary};
    margin-bottom: 1.5rem;
}}

.feature-card h3 {{
    font-size: 1.5rem;
    margin-bottom: 1rem;
    color: #2c3e50;
}}

.feature-card p {{
    color: #6c757d;
    line-height: 1.7;
}}

/* About Section */
.about {{
    padding: 100px 0;
}}

.about-content {{
    text-align: center;
    max-width: 800px;
    margin: 0 auto;
}}

.about-content p {{
    font-size: 1.2rem;
    color: #6c757d;
    margin-bottom: 3rem;
    line-height: 1.8;
}}

.stats {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 2rem;
    margin-top: 3rem;
}}

.stat {{
    text-align: center;
    padding: 2rem;
    background: {accent};
    border-radius: 15px;
    transition: transform 0.3s ease;
}}

.stat:hover {{
    transform: scale(1.05);
}}

.stat h3 {{
    font-size: 3rem;
    color: {primary};
    font-weight: bold;
    margin-bottom: 0.5rem;
}}

.stat p {{
    color: #6c757d;
    font-weight: 500;
}}

/* Contact Section */
.contact {{
    padding: 100px 0;
    background: #f8fafc;
}}

.contact-content {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    align-items: start;
}}

.contact-info {{
    display: flex;
    flex-direction: column;
    gap: 2rem;
}}

.contact-item {{
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1.5rem;
    background: white;
    border-radius: 10px;
    box-shadow: 0 3px 15px rgba(0, 0, 0, 0.1);
}}

.contact-item i {{
    font-size: 1.5rem;
    color: {primary};
    width: 30px;
}}

.contact-item h4 {{
    color: #2c3e50;
    margin-bottom: 0.5rem;
}}

.contact-item p {{
    color: #6c757d;
    margin: 0;
}}

.contact-form {{
    background: white;
    padding: 2.5rem;
    border-radius: 15px;
    box-shadow: 0 5px 25px rgba(0, 0, 0, 0.1);
}}

.form-row {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
}}

.form-group {{
    margin-bottom: 1.5rem;
}}

.form-group input,
.form-group textarea {{
    width: 100%;
    padding: 15px;
    border: 2px solid #e9ecef;
    border-radius: 8px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
}}

.form-group input:focus,
.form-group textarea:focus {{
    outline: none;
    border-color: {primary};
}}

.form-group textarea {{
    min-height: 120px;
    resize: vertical;
}}

/* Footer */
.footer {{
    background: #2c3e50;
    color: white;
    padding: 50px 0 20px;
}}

.footer-content {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 3rem;
    margin-bottom: 2rem;
}}

.footer-section h3,
.footer-section h4 {{
    margin-bottom: 1rem;
    color: {primary};
}}

.footer-section p,
.footer-section li {{
    color: #bbb;
    margin-bottom: 0.5rem;
}}

.footer-section ul {{
    list-style: none;
}}

.footer-section a {{
    color: #bbb;
    text-decoration: none;
    transition: color 0.3s ease;
}}

.footer-section a:hover {{
    color: {primary};
}}

.social-links {{
    display: flex;
    gap: 1rem;
    margin-top: 1rem;
}}

.social-links a {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 40px;
    height: 40px;
    background: {primary};
    color: white;
    border-radius: 50%;
    transition: all 0.3s ease;
}}

.social-links a:hover {{
    background: {secondary};
    transform: translateY(-3px);
}}

.footer-bottom {{
    text-align: center;
    padding-top: 2rem;
    border-top: 1px solid #444;
    color: #bbb;
}}

/* Animations */
@keyframes fadeInUp {{
    from {{
        opacity: 0;
        transform: translateY(30px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

/* Mobile Responsive */
@media (max-width: 768px) {{
    .hero-title {{
        font-size: 2.5rem;
    }}
    
    .hero-subtitle {{
        font-size: 1.1rem;
    }}
    
    .hero-buttons {{
        flex-direction: column;
        align-items: center;
    }}
    
    .contact-content {{
        grid-template-columns: 1fr;
        gap: 2rem;
    }}
    
    .form-row {{
        grid-template-columns: 1fr;
    }}
    
    .nav-menu {{
        display: none;
    }}
    
    .features-grid {{
        grid-template-columns: 1fr;
    }}
    
    .stats {{
        grid-template-columns: 1fr;
    }}
}}'''

    return css

def generate_js(has_contact_form, has_navbar, has_gallery):
    """Generate JavaScript based on features"""
    
    js = '''// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            const offsetTop = target.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.style.background = 'rgba(255, 255, 255, 0.98)';
            navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
        } else {
            navbar.style.background = 'rgba(255, 255, 255, 0.95)';
            navbar.style.boxShadow = '0 2px 10px rgba(0, 0, 0, 0.1)';
        }
    }
});

// Animation on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe elements for animation
document.querySelectorAll('.feature-card, .stat, .contact-item').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
});'''

    if has_contact_form:
        js += '''

// Contact form handling
document.getElementById('contactForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    // Get form data
    const formData = new FormData(this);
    const data = Object.fromEntries(formData);
    
    // Simple validation
    if (!data.name || !data.email || !data.message) {
        alert('Please fill in all required fields.');
        return;
    }
    
    // Email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(data.email)) {
        alert('Please enter a valid email address.');
        return;
    }
    
    // Simulate form submission
    const submitBtn = this.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    submitBtn.textContent = 'Sending...';
    submitBtn.disabled = true;
    
    setTimeout(() => {
        alert('Thank you for your message! We will get back to you soon.');
        this.reset();
        submitBtn.textContent = originalText;
        submitBtn.disabled = false;
    }, 2000);
});'''

    js += '''

// Add loading animation
window.addEventListener('load', function() {
    document.body.style.opacity = '0';
    document.body.style.transition = 'opacity 0.3s ease';
    
    setTimeout(() => {
        document.body.style.opacity = '1';
    }, 100);
});

// Statistics counter animation
function animateCounters() {
    const counters = document.querySelectorAll('.stat h3');
    
    counters.forEach(counter => {
        const target = parseInt(counter.textContent.replace(/\D/g, ''));
        const duration = 2000;
        const step = target / (duration / 16);
        let current = 0;
        
        const timer = setInterval(() => {
            current += step;
            if (current >= target) {
                counter.textContent = target + (counter.textContent.includes('+') ? '+' : '');
                clearInterval(timer);
            } else {
                counter.textContent = Math.floor(current) + (counter.textContent.includes('+') ? '+' : '');
            }
        }, 16);
    });
}

// Trigger counter animation when stats section is visible
const statsSection = document.querySelector('.stats');
if (statsSection) {
    const statsObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateCounters();
                statsObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });
    
    statsObserver.observe(statsSection);
}

console.log('Website loaded successfully! Generated by CodeGen Pro.');'''

    return js

def extract_title_from_text(text):
    """Extract a more meaningful title from the input text"""
    company_name = extract_company_name(text)
    
    if 'landing' in text.lower():
        return f"{company_name} - Landing Page"
    elif 'portfolio' in text.lower():
        return f"{company_name} - Portfolio"
    elif 'restaurant' in text.lower() or 'food' in text.lower():
        return f"{company_name} - Restaurant"
    elif 'tech' in text.lower() or 'startup' in text.lower():
        return f"{company_name} - Technology Solutions"
    else:
        return f"{company_name} - Website"
