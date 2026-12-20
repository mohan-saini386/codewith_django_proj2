from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.

# def home( request ):
#     return HttpResponse ( "hiii bro home page")

# def dy(request, x):
#     return HttpResponse (f" hellow bother {x} ")

# def box( request ):
#     return HttpResponse ( " hellow , This is a Box Home View .")


# def box1( request ):
#     return HttpResponse ( " hellow , This is a Box1 Home View 1. ")

# def box2( request ):
#     return HttpResponse ( " hellow , This is a Box2 Home View 2. ")

# def box3( request ):
#     return HttpResponse ( " hellow , This is a Box3 Home View 3. ")

def home(request):
    return HttpResponse ("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Mohan | Personal Portfolio</title>

        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                background: #0f172a;
                color: white;
                min-height: 100vh;
            }

            /* Navbar */
            nav {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 22px 8%;
                background: rgba(15, 23, 42, 0.9);
            }

            .logo {
                font-size: 25px;
                font-weight: bold;
                color: #38bdf8;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin-left: 25px;
                font-size: 15px;
                transition: 0.3s;
            }

            nav a:hover {
                color: #38bdf8;
            }

            /* Hero Section */
            .hero {
                min-height: 85vh;
                display: flex;
                align-items: center;
                justify-content: space-between;
                padding: 60px 10%;
                flex-wrap: wrap;
                gap: 40px;
                background:
                    radial-gradient(circle at 80% 30%,
                    #164e63 0%, transparent 35%),
                    #0f172a;
            }

            .hero-content {
                max-width: 600px;
                animation: fadeIn 1.2s ease;
            }

            .tag {
                display: inline-block;
                color: #38bdf8;
                background: rgba(56,189,248,0.12);
                padding: 10px 18px;
                border-radius: 30px;
                margin-bottom: 25px;
                border: 1px solid #164e63;
            }

            h1 {
                font-size: 58px;
                line-height: 1.2;
                margin-bottom: 20px;
            }

            h1 span {
                color: #38bdf8;
            }

            .hero-content p {
                color: #cbd5e1;
                font-size: 18px;
                line-height: 1.8;
                margin-bottom: 30px;
            }

            .buttons a {
                display: inline-block;
                padding: 14px 28px;
                border-radius: 8px;
                text-decoration: none;
                margin-right: 12px;
                margin-bottom: 10px;
                font-weight: bold;
                transition: 0.3s;
            }

            .primary {
                background: #38bdf8;
                color: #0f172a;
            }

            .secondary {
                border: 1px solid #38bdf8;
                color: #38bdf8;
            }

            .buttons a:hover {
                transform: translateY(-5px);
                box-shadow: 0 5px 20px rgba(56,189,248,0.3);
            }

            /* Profile Card */
            .profile-card {
                width: 300px;
                padding: 40px 25px;
                text-align: center;
                border-radius: 20px;
                background: rgba(255,255,255,0.07);
                border: 1px solid rgba(255,255,255,0.15);
                box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                animation: float 3s ease-in-out infinite;
            }

            .avatar {
                width: 120px;
                height: 120px;
                border-radius: 50%;
                margin: auto auto 20px;
                background: linear-gradient(135deg,
                    #38bdf8, #6366f1);
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 55px;
                font-weight: bold;
                color: white;
            }

            .profile-card h2 {
                margin-bottom: 10px;
            }

            .profile-card p {
                color: #94a3b8;
                line-height: 1.6;
            }

            /* Highlights */
            .highlights {
                padding: 50px 10%;
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
            }

            .highlight-card {
                background: #1e293b;
                padding: 25px;
                border-radius: 12px;
                border: 1px solid #334155;
                transition: 0.3s;
            }

            .highlight-card:hover {
                transform: translateY(-8px);
                border-color: #38bdf8;
            }

            .highlight-card h3 {
                color: #38bdf8;
                margin-bottom: 12px;
            }

            .highlight-card p {
                color: #cbd5e1;
                line-height: 1.6;
            }

            footer {
                text-align: center;
                padding: 25px;
                color: #94a3b8;
                border-top: 1px solid #334155;
            }

            @keyframes float {
                0%, 100% { transform: translateY(0); }
                50% { transform: translateY(-15px); }
            }

            @keyframes fadeIn {
                from {
                    opacity: 0;
                    transform: translateY(30px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            @media(max-width: 768px) {
                nav {
                    flex-direction: column;
                    gap: 18px;
                }

                nav a {
                    margin: 0 8px;
                }

                h1 {
                    font-size: 40px;
                }

                .hero {
                    justify-content: center;
                    text-align: center;
                }

                .profile-card {
                    width: 100%;
                    max-width: 300px;
                }
            }
        </style>
    </head>

    <body>

        <nav>
            <div class="logo">MOHAN.</div>

            <div>
                <a href="/">Home</a>
                <a href="/about/">About</a>
                <a href="#skills">Skills</a>
                <a href="mailto:mohan@example.com">Contact</a>
            </div>
        </nav>

        <section class="hero">

            <div class="hero-content">

                <div class="tag">
                    ✨ Welcome to my Portfolio
                </div>

                <h1>
                    Hi, I'm <span>Mohan</span><br>
                    Quality Meets Technology.
                </h1>

                <p>
                    I am an SSQE professional working at a
                    multinational company. I am passionate about
                    software quality, technology, problem-solving
                    and continuous learning.
                </p>

                <div class="buttons">
                    <a href="/about/" class="primary">
                        Explore About Me →
                    </a>

                    <a href="#skills" class="secondary">
                        My Expertise
                    </a>
                </div>

            </div>

            <div class="profile-card">

                <div class="avatar">M</div>

                <h2>Mohan</h2>

                <p>SSQE Professional</p>
                <p>Technology Enthusiast 🚀</p>

            </div>

        </section>

        <section class="highlights" id="skills">

            <div class="highlight-card">
                <h3>💻 Software Quality</h3>
                <p>
                    Focused on delivering reliable and
                    high-quality software products.
                </p>
            </div>

            <div class="highlight-card">
                <h3>🔍 Testing Mindset</h3>
                <p>
                    Passionate about finding issues and
                    improving application quality.
                </p>
            </div>

            <div class="highlight-card">
                <h3>🚀 Continuous Learning</h3>
                <p>
                    Always exploring new technologies and
                    improving my technical skills.
                </p>
            </div>

        </section>

        <footer>
            © 2026 Mohan | Built with Django & ❤️
        </footer>

    </body>
    </html>
    """

)

def about(request):
    return HttpResponse ("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>About Mohan</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                color: #333;
            }

            nav {
                background: #172554;
                color: white;
                padding: 20px 10%;
            }

            .container {
                max-width: 900px;
                margin: 60px auto;
                padding: 40px;
                background: white;
                border-radius: 12px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.08);
            }

            h1 {
                color: #172554;
                margin-bottom: 15px;
            }

            h2 {
                margin-top: 25px;
                margin-bottom: 12px;
                color: #2563eb;
            }

            p {
                line-height: 1.8;
                color: #555;
                font-size: 16px;
            }

            .role {
                color: #2563eb;
                font-weight: bold;
                margin-bottom: 20px;
            }

            .skills {
                margin-top: 15px;
            }

            .skills span {
                display: inline-block;
                background: #dbeafe;
                color: #1e40af;
                padding: 8px 15px;
                margin: 5px;
                border-radius: 20px;
                font-size: 14px;
            }

            footer {
                text-align: center;
                background: #172554;
                color: white;
                padding: 20px;
                margin-top: 50px;
            }

            @media(max-width: 600px) {
                .container {
                    margin: 25px 15px;
                    padding: 25px;
                }
            }
        </style>
    </head>

    <body>

        <nav>
            <h2 style="color:white; margin:0;">Mohan | Portfolio</h2>
        </nav>

        <div class="container">

            <h1>Hello, I'm Mohan!</h1>

            <p class="role">
                Software Quality Engineering Professional (SSQE)
            </p>

            <p>
                Welcome to my personal portfolio. I am Mohan,
                currently working as an SSQE professional at a
                multinational company (MNC).
            </p>

            <h2>About Me</h2>

            <p>
                I am passionate about software quality, technology,
                and continuous learning. I enjoy understanding
                applications, identifying issues, improving software
                quality, and ensuring that products deliver a great
                user experience.
            </p>

            <h2>Professional Interests</h2>

            <div class="skills">
                <span>Software Quality</span>
                <span>Software Testing</span>
                <span>Problem Solving</span>
                <span>Technology</span>
                <span>Continuous Learning</span>
            </div>

            <h2>My Goal</h2>

            <p>
                My goal is to continuously improve my technical
                knowledge, explore new technologies, and grow
                professionally while contributing to high-quality
                software products.
            </p>

        </div>

        <footer>
            © 2026 Mohan | All Rights Reserved
        </footer>

    </body>
    </html>
    """)

def profile(request, username):
    return HttpResponse (username)

def mobile(reqoest, mob):
    return HttpResponse (f" this is mob pag {mob}. ")

def info(request, name, age, city,):
    return HttpResponse (f" name: {name}, age: {age}, City: {city}")
