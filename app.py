from flask import Flask, render_template, request
import smtplib, random, string, time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ''
    if request.method == 'POST':
        try:
            your_email = request.form['your_email']
            your_app_password = request.form['your_app_password']
            recipient_email = request.form['recipient_email']
            subject_input = request.form['subject']
            body_input = request.form['body']
            number_of_emails = int(request.form['count'])

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(your_email, your_app_password)

            for i in range(number_of_emails):
                random_id = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
                message_id = f"<{random_id}@gmail.com>"
                current_date = datetime.now().strftime("%a, %d %b %Y %H:%M:%S")

                msg = MIMEMultipart()
                msg['From'] = your_email
                msg['To'] = recipient_email
                msg['Subject'] = f"{subject_input} #{i+1}"
                msg['Message-ID'] = message_id
                msg['Date'] = current_date

                html_content = f"""
                <html>
                    <body style='color:#FF4C4C;'>
                        <h3>📤 Message #{i+1}</h3>
                        <p>{body_input}</p>
                        <br><b>— Sent via CyberGhost BlackHat Mailer</b>
                    </body>
                </html>
                """
                msg.attach(MIMEText(html_content, 'html'))
                server.sendmail(your_email, recipient_email, msg.as_string())
                time.sleep(2)

            server.quit()
            message = "✅ All emails sent successfully!"

        except Exception as e:
            message = f"❌ Error: {e}"

    return render_template('index.html', message=message)
