from flask import Flask

app= Flask(__name__)

def Finbot(user_input):
    if user_input== 'What was the total revenue of Apple in 2024?':
        return 'The Total Revenue of Apple by 2024 FY end was $4,16,16,10,00,000.00'
    elif user_input== 'What was the total revenue of Microsoft in 2024?':
        return 'The Total Revenue of Microsoft by 2024 FY end was $2,81,72,40,00,000.00'
    elif user_input== 'What was the total revenue of Tesla in 2024?':
        return 'The Total Revenue of Tesla by 2024 FY end was $97,69,00,00,000.00'
    elif user_input== 'What was the net income of Microsoft in 2024?':
        return 'The Net Income of Microsoft by 2024 FY end was $1,01,83,20,00,000.00'
    elif user_input== 'What was the growth in revenue of Tesla from 2022 to 2023?':
        return 'The Revenue Growth of Tesla from 2022 to 2023 was 18.795267%'
    elif user_input== 'What was the growth in revenue of Microsoft from 2023 to 2024?':
        return 'The Revenue Growth of Apple from 2023 to 2024 was 14.932156%'   
    elif user_input== 'What was the total assets value of Tesla in 2024?':
        return 'The Total Assets value of Tesla in 2024 was $1,22,07,00,00,000.00'
    elif user_input== 'What was the total assets value of Microsoft in 2024?':
        return 'The Total Assets value of Microsoft in 2024 was $6,19,00,30,00,000.00'
    elif user_input== 'What was the cash flow from OA of Apple in 2023?':
        return 'The Cash Flows from Operating Activities of Apple in 2023 was $1,18,25,40,00,000.00'
    elif user_input== 'What was the cash flow from OA of Microsoft in 2024 FY end?':
        return 'The Cash Flows from Operating Activities of Microsoft in 2024 was $1,36,16,20,00,000.00'
    else:
        return 'Oops! Sorry! I can only answer predefined queries.'


@app.route('/', methods=['GET', 'POST'])
def interface():
    if request.method == 'POST':
        user_input = request.form['user_input']
        reply = Finbot(user_input) 
    return render_template('index.html', user_input=user_input, reply=reply)

if __name__ == '__main__':
    app.run(debug=True)