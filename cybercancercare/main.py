from flask import Flask, render_template, request

app = Flask(__name__)

# Route for the homepage (index.html)
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle form submission or any action
@app.route('/process/', methods=['POST'])
#process for response for user input
def process ():
    user_input = request.form.get('input')
    if user_input and "weight loss" in user_input.lower():

        return render_template('index3.html', response="It is a type of symptom of cancer, you can discuss about it from doctor, but it is not a symptom of cancer at all, if you are not consuming the required food as your body need so for that also your body is facing weight loss, but if you are consuming the required food as your body need and still weight is loosing so you can talk to your nearest doctor as fast it is possible because it can be a symptom of cancer.")
    if user_input and "weakness" in user_input.lower():
        return render_template('index3.html', response="AAAAhhhhhh....... it can be an symptom of cancer if you are not taking sufficient water and food then it is not a symptom of cancer or if you have fever for a long time and then you are facing weakness so it is normal, but if you are taking sufficient food and water without any fever the it will be a symptom of cancer. CAUTION:- Fever for a long time is also a type of symptom of cancer.")

    if user_input and "night swats" in user_input.lower():
        return render_template('index3.html', response="Coming night swats while sleeping is a kind of symptom of cancer if it is coming while sleeping after taking the medicines of fever then it is normal but if it is coming regularly without fever so then it can be a symptom of cancer.")
    if user_input and "pain" in user_input.lower():
        return render_template('index3.html', response="If you are facing pain in your body's area or in joints so you can talk to your doctor, it is not an symptom of cancer at all but if it is happening for a long time then only it can be a symptom of cancer.")
    if user_input and "skin" in user_input.lower():
        return render_template('index3.html', response="If your body is facing some skin changes while taking any creme or body lotion so you can talk to a skin specialist, if you are not taking any type of creme or body lotion then only it can be a symptom of cancer, mainly skin cancer.")
    if user_input and "swallowing" in user_input.lower():
        return render_template('index3.html', response="If you are facing difficulty or problem while swallowing the food so please talk to a doctor because it is not normal and it can be a symptom of cancer.")
    if user_input and "indigestion" in user_input.lower():
        return render_template('index3.html', response="Indigestion can occur by acidity and other reasons but unexpected indigestion can be a symptom of cancer")
    if user_input and "urine" or "urinating" in user_input.lower():
        return render_template('index3.html', response="If you are facing some difficulty while urinating, so it is not normal, you have talk to your nearset doctor as fast it is possible, it can be a symptom of cancer")

    if user_input and "bleeding" in user_input.lower():
        return render_template('index3.html', response="If your body is producing blood from your lower abdomen or from mouth or nose, then it can be a symptom of cancer, if your lower abdomen, nose, or mouth has some injury then it is normal.")
    if user_input and "rashes" in user_input.lower():
        return render_template('index3.html', response="If your skin has some rashes or swelling on skin while taking any creme or body lotion then it is normal, but if you are not taking any beauty body lotion or creme for your body then it is not normal it can be a symptom of cancer. CAUTION: If the rasher are there in your private parts then it is normal. CAUTION: Do not take any beauty body lotion or creme in your private part, expect medical creme or lotion.")
    else:
        return render_template('index3.html', response="AAAHHHHHH....... I SEE WHERE THE PROBLEM IS COMING, PLEASE CHECK YOU SPELLING OR ENTER AN INPUT, IF YOUR SPELLING IS CORRECT THEN IT IS NOT AN SYMPTOM OF CANCER.")


if __name__ == '__main__':
    app.run(debug=True)