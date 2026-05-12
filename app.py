from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Professional Electrician</title>

    <style>
        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family: Arial, sans-serif;
        }

        body{
            background:#f4f4f4;
            color:#222;
        }

        header{
            background:#0d1b2a;
            color:white;
            padding:20px 50px;
            display:flex;
            justify-content:space-between;
            align-items:center;
        }

        header h1{
            color:#ffd60a;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin-left:20px;
            font-weight:bold;
        }

        .hero{
            height:90vh;
            background:linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),
            url('https://images.unsplash.com/photo-1581092921461-eab62e97a780?q=80&w=1400') center/cover;
            display:flex;
            justify-content:center;
            align-items:center;
            text-align:center;
            color:white;
            padding:20px;
        }

        .hero-content h2{
            font-size:55px;
            margin-bottom:20px;
        }

        .hero-content p{
            font-size:20px;
            margin-bottom:30px;
        }

        .btn{
            background:#ffd60a;
            color:#000;
            padding:15px 30px;
            text-decoration:none;
            font-weight:bold;
            border-radius:5px;
        }

        section{
            padding:80px 50px;
        }

        .services{
            display:grid;
            grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
            gap:20px;
            margin-top:40px;
        }

        .card{
            background:white;
            padding:30px;
            border-radius:10px;
            box-shadow:0 5px 15px rgba(0,0,0,0.1);
            transition:0.3s;
        }

        .card:hover{
            transform:translateY(-10px);
        }

        .card h3{
            margin-bottom:15px;
            color:#0d1b2a;
        }

        .contact{
            background:#0d1b2a;
            color:white;
            text-align:center;
        }

        .contact h2{
            margin-bottom:20px;
        }

        footer{
            background:#000;
            color:white;
            text-align:center;
            padding:20px;
        }
    </style>
</head>

<body>

<header>
    <h1>ElectricPro</h1>

    <nav>
        <a href="#">Home</a>
        <a href="#">Services</a>
        <a href="#">About</a>
        <a href="#">Contact</a>
    </nav>
</header>

<section class="hero">
    <div class="hero-content">
        <h2>Professional Electrician Services</h2>
        <p>Reliable • Safe • Fast Electrical Solutions</p>
        <a href="#" class="btn">Get a Free Quote</a>
    </div>
</section>

<section>
    <h2 style="text-align:center;">Our Services</h2>

    <div class="services">

        <div class="card">
            <h3>Electrical Installation</h3>
            <p>Professional installation for homes and businesses.</p>
        </div>

        <div class="card">
            <h3>Lighting Solutions</h3>
            <p>Modern indoor and outdoor lighting systems.</p>
        </div>

        <div class="card">
            <h3>Emergency Repairs</h3>
            <p>24/7 emergency electrical repair services.</p>
        </div>

        <div class="card">
            <h3>Maintenance</h3>
            <p>Complete maintenance and electrical inspections.</p>
        </div>

    </div>
</section>

<section class="contact">
    <h2>Contact Us</h2>
    <p>Phone: +213 000 000 000</p>
    <p>Email: contact@electricpro.com</p>
</section>

<footer>
    <p>© 2026 ElectricPro - All Rights Reserved</p>
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)