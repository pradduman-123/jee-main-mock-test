from flask import Flask, render_template, request, redirect, url_for, session
import time

app = Flask(__name__)
app.secret_key = "jee_mock_secret"

questions = [

# ===================== PHYSICS (1–25) =====================

{"id":1,"question":"The SI unit of electric field is:","options":["N/C","V/m","Both A and B","C/N"],"answer":"Both A and B","section":"Physics"},
{"id":2,"question":"A body moves with uniform circular motion. Which quantity remains constant?","options":["Velocity","Acceleration","Speed","Displacement"],"answer":"Speed","section":"Physics"},
{"id":3,"question":"The dimensional formula of impulse is:","options":["MLT⁻¹","MLT⁻²","ML²T⁻¹","ML²T⁻²"],"answer":"MLT⁻¹","section":"Physics"},
{"id":4,"question":"Work done by centripetal force in circular motion is:","options":["Positive","Negative","Zero","Maximum"],"answer":"Zero","section":"Physics"},
{"id":5,"question":"SI unit of magnetic flux is:","options":["Tesla","Weber","Henry","Gauss"],"answer":"Weber","section":"Physics"},

{"id":6,"question":"Which of the following is a scalar quantity?","options":["Velocity","Momentum","Acceleration","Energy"],"answer":"Energy","section":"Physics"},
{"id":7,"question":"Young’s modulus has the same unit as:","options":["Pressure","Force","Energy","Strain"],"answer":"Pressure","section":"Physics"},
{"id":8,"question":"The escape velocity from Earth depends on:","options":["Mass of body","Mass of Earth","Shape of body","Temperature"],"answer":"Mass of Earth","section":"Physics"},
{"id":9,"question":"Which law explains photoelectric effect?","options":["Newton’s law","Ohm’s law","Einstein’s equation","Hooke’s law"],"answer":"Einstein’s equation","section":"Physics"},
{"id":10,"question":"The frequency of AC supply in India is:","options":["50 Hz","60 Hz","100 Hz","25 Hz"],"answer":"50 Hz","section":"Physics"},

{"id":11,"question":"Which particle has zero rest mass?","options":["Electron","Proton","Neutron","Photon"],"answer":"Photon","section":"Physics"},
{"id":12,"question":"The unit of resistivity is:","options":["ohm","ohm-meter","ohm/m","meter/ohm"],"answer":"ohm-meter","section":"Physics"},
{"id":13,"question":"Which wave is used in radar?","options":["Infrared","Microwave","X-ray","Ultraviolet"],"answer":"Microwave","section":"Physics"},
{"id":14,"question":"The force responsible for nuclear stability is:","options":["Gravitational","Electromagnetic","Strong nuclear","Weak nuclear"],"answer":"Strong nuclear","section":"Physics"},
{"id":15,"question":"The slope of velocity-time graph gives:","options":["Velocity","Acceleration","Displacement","Momentum"],"answer":"Acceleration","section":"Physics"},

{"id":16,"question":"Which lens always forms virtual image?","options":["Convex","Concave","Plano-convex","Biconvex"],"answer":"Concave","section":"Physics"},
{"id":17,"question":"The energy of photon is proportional to:","options":["Wavelength","Frequency","Speed","Amplitude"],"answer":"Frequency","section":"Physics"},
{"id":18,"question":"Unit of electric current is:","options":["Volt","Coulomb","Ampere","Ohm"],"answer":"Ampere","section":"Physics"},
{"id":19,"question":"Which gas is used in filling electric bulbs?","options":["Oxygen","Hydrogen","Nitrogen","Argon"],"answer":"Argon","section":"Physics"},
{"id":20,"question":"Time period of a simple pendulum depends on:","options":["Mass","Length","Amplitude","Color"],"answer":"Length","section":"Physics"},

{"id":21,"question":"Which phenomenon proves wave nature of light?","options":["Photoelectric effect","Compton effect","Interference","Pair production"],"answer":"Interference","section":"Physics"},
{"id":22,"question":"SI unit of power is:","options":["Joule","Watt","Newton","Volt"],"answer":"Watt","section":"Physics"},
{"id":23,"question":"Which quantity is conserved in elastic collision?","options":["Momentum","Energy","Both","None"],"answer":"Both","section":"Physics"},
{"id":24,"question":"Which device converts AC to DC?","options":["Transformer","Rectifier","Inductor","Capacitor"],"answer":"Rectifier","section":"Physics"},
{"id":25,"question":"Speed of light in vacuum is approximately:","options":["3×10⁸ m/s","3×10⁶ m/s","3×10⁵ m/s","3×10⁴ m/s"],"answer":"3×10⁸ m/s","section":"Physics"},

# ===================== CHEMISTRY (26–50) =====================

{"id":26,"question":"Atomic number of oxygen is:","options":["6","7","8","16"],"answer":"8","section":"Chemistry"},
{"id":27,"question":"pH of pure water at 25°C is:","options":["1","5","7","14"],"answer":"7","section":"Chemistry"},
{"id":28,"question":"Avogadro number is:","options":["6.02×10²³","3×10⁸","1.6×10⁻¹⁹","9.8"],"answer":"6.02×10²³","section":"Chemistry"},
{"id":29,"question":"Which gas is called laughing gas?","options":["NO₂","N₂O","CO₂","NH₃"],"answer":"N₂O","section":"Chemistry"},
{"id":30,"question":"HCl is a:","options":["Weak acid","Strong acid","Base","Salt"],"answer":"Strong acid","section":"Chemistry"},

{"id":31,"question":"Which element has highest electronegativity?","options":["Oxygen","Nitrogen","Fluorine","Chlorine"],"answer":"Fluorine","section":"Chemistry"},
{"id":32,"question":"Rusting of iron is an example of:","options":["Reduction","Oxidation","Neutralization","Displacement"],"answer":"Oxidation","section":"Chemistry"},
{"id":33,"question":"The gas used in Haber process is:","options":["O₂","N₂","CO₂","SO₂"],"answer":"N₂","section":"Chemistry"},
{"id":34,"question":"Which acid is present in vinegar?","options":["Citric","Acetic","Formic","Lactic"],"answer":"Acetic","section":"Chemistry"},
{"id":35,"question":"The central atom in NH₃ is:","options":["Hydrogen","Nitrogen","Oxygen","Carbon"],"answer":"Nitrogen","section":"Chemistry"},

{"id":36,"question":"Which compound shows hydrogen bonding?","options":["CH₄","NH₃","CO₂","HCl"],"answer":"NH₃","section":"Chemistry"},
{"id":37,"question":"The unit of molarity is:","options":["mol/kg","mol/L","g/L","mol"],"answer":"mol/L","section":"Chemistry"},
{"id":38,"question":"Which metal is liquid at room temperature?","options":["Iron","Mercury","Copper","Aluminium"],"answer":"Mercury","section":"Chemistry"},
{"id":39,"question":"Which vitamin is produced in skin by sunlight?","options":["Vitamin A","Vitamin B","Vitamin C","Vitamin D"],"answer":"Vitamin D","section":"Chemistry"},
{"id":40,"question":"Which gas turns lime water milky?","options":["O₂","CO₂","H₂","N₂"],"answer":"CO₂","section":"Chemistry"},

{"id":41,"question":"The hybridization of carbon in methane is:","options":["sp","sp²","sp³","dsp²"],"answer":"sp³","section":"Chemistry"},
{"id":42,"question":"Which acid is used in car batteries?","options":["Nitric","Sulphuric","Hydrochloric","Acetic"],"answer":"Sulphuric","section":"Chemistry"},
{"id":43,"question":"Which element is present in all organic compounds?","options":["Hydrogen","Oxygen","Carbon","Nitrogen"],"answer":"Carbon","section":"Chemistry"},
{"id":44,"question":"The pH of acidic solution is:","options":["<7","=7",">7","0"],"answer":"<7","section":"Chemistry"},
{"id":45,"question":"Which is a noble gas?","options":["Nitrogen","Oxygen","Helium","Hydrogen"],"answer":"Helium","section":"Chemistry"},

{"id":46,"question":"Which compound is used as bleaching agent?","options":["NaCl","CaOCl₂","Na₂CO₃","KCl"],"answer":"CaOCl₂","section":"Chemistry"},
{"id":47,"question":"The most reactive alkali metal is:","options":["Li","Na","K","Cs"],"answer":"Cs","section":"Chemistry"},
{"id":48,"question":"The law of conservation of mass was given by:","options":["Dalton","Lavoisier","Avogadro","Bohr"],"answer":"Lavoisier","section":"Chemistry"},
{"id":49,"question":"Which compound gives blue color with starch?","options":["Iodine","Chlorine","Bromine","Sulphur"],"answer":"Iodine","section":"Chemistry"},
{"id":50,"question":"Which gas is essential for respiration?","options":["Nitrogen","Carbon dioxide","Oxygen","Hydrogen"],"answer":"Oxygen","section":"Chemistry"},

# ===================== MATHEMATICS (51–75) =====================

{"id":51,"question":"Derivative of x² is:","options":["x","2x","x²","2"],"answer":"2x","section":"Mathematics"},
{"id":52,"question":"Value of sin²θ + cos²θ is:","options":["0","1","2","Depends"],"answer":"1","section":"Mathematics"},
{"id":53,"question":"If f(x)=3x+2, then f(1)=?","options":["3","5","2","1"],"answer":"5","section":"Mathematics"},
{"id":54,"question":"The graph of y = mx + c is a:","options":["Parabola","Circle","Straight line","Ellipse"],"answer":"Straight line","section":"Mathematics"},
{"id":55,"question":"Integral of 1 dx is:","options":["x","1","x + C","C"],"answer":"x + C","section":"Mathematics"},

{"id":56,"question":"The value of log₁₀1 is:","options":["0","1","10","Undefined"],"answer":"0","section":"Mathematics"},
{"id":57,"question":"If a matrix has determinant zero, it is:","options":["Invertible","Singular","Identity","Scalar"],"answer":"Singular","section":"Mathematics"},
{"id":58,"question":"The solution of x²=4 is:","options":["2","-2","±2","0"],"answer":"±2","section":"Mathematics"},
{"id":59,"question":"The value of tan 45° is:","options":["0","1","√3","∞"],"answer":"1","section":"Mathematics"},
{"id":60,"question":"Slope of x-axis is:","options":["0","1","∞","-1"],"answer":"0","section":"Mathematics"},

{"id":61,"question":"If A and B are sets, then A ∩ B means:","options":["Union","Intersection","Difference","Subset"],"answer":"Intersection","section":"Mathematics"},
{"id":62,"question":"The degree of polynomial x³ + x² is:","options":["2","3","1","0"],"answer":"3","section":"Mathematics"},
{"id":63,"question":"If sinθ=0, then θ can be:","options":["0°","90°","45°","60°"],"answer":"0°","section":"Mathematics"},
{"id":64,"question":"The distance formula in coordinate geometry is derived from:","options":["Pythagoras theorem","Triangle law","Cosine rule","Area theorem"],"answer":"Pythagoras theorem","section":"Mathematics"},
{"id":65,"question":"The value of e⁰ is:","options":["0","1","e","Undefined"],"answer":"1","section":"Mathematics"},

{"id":66,"question":"The mean of first n natural numbers is:","options":["n","(n+1)/2","n/2","n²"],"answer":"(n+1)/2","section":"Mathematics"},
{"id":67,"question":"The probability of a sure event is:","options":["0","1","0.5","Depends"],"answer":"1","section":"Mathematics"},
{"id":68,"question":"If a triangle has sides 3,4,5 it is:","options":["Equilateral","Isosceles","Right angled","Obtuse"],"answer":"Right angled","section":"Mathematics"},
{"id":69,"question":"The number of solutions of x²+1=0 is:","options":["0","1","2","Infinite"],"answer":"0","section":"Mathematics"},
{"id":70,"question":"sin 30° equals:","options":["1","0","1/2","√3/2"],"answer":"1/2","section":"Mathematics"},

{"id":71,"question":"If A = πr², then dA/dr is:","options":["πr","2πr","πr²","2π"],"answer":"2πr","section":"Mathematics"},
{"id":72,"question":"The value of cos 0° is:","options":["0","1","-1","∞"],"answer":"1","section":"Mathematics"},
{"id":73,"question":"Which is an even function?","options":["sin x","cos x","tan x","sec x"],"answer":"cos x","section":"Mathematics"},
{"id":74,"question":"The roots of x²−9=0 are:","options":["3","-3","±3","0"],"answer":"±3","section":"Mathematics"},
{"id":75,"question":"If determinant of a matrix is non-zero, then inverse exists:","options":["Always","Never","Sometimes","Depends"],"answer":"Always","section":"Mathematics"}

]


TEST_TIME = 3 * 60 * 60  # 3 hours

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/start")
def start():
    session["start_time"] = int(time.time())
    session["responses"] = {}
    session["review"] = []
    return redirect(url_for("test", qno=1))

@app.route("/test/<int:qno>")
def test(qno):
    elapsed = int(time.time()) - session.get("start_time", 0)
    remaining = max(TEST_TIME - elapsed, 0)

    responses = session.get("responses", {})
    review = session.get("review", [])

    return render_template(
        "test.html",
        questions=questions,
        qno=qno,
        responses=responses,
        review=review,
        remaining=remaining
    )

@app.route("/save", methods=["POST"])
def save():
    qno = int(request.form["qno"])
    action = request.form["action"]
    answer = request.form.get("option")

    responses = session.get("responses", {})
    review = session.get("review", [])

    if answer:
        responses[str(qno)] = answer

    if action == "review":
        if qno not in review:
            review.append(qno)

    if action == "clear":
        responses.pop(str(qno), None)
        if qno in review:
            review.remove(qno)

    session["responses"] = responses
    session["review"] = review

    next_q = qno + 1 if qno < 75 else qno
    return redirect(url_for("test", qno=next_q))

@app.route("/submit")
def submit():
    responses = session.get("responses", {})
    score = 0
    correct = wrong = unattempted = 0

    for q in questions:
        qid = str(q["id"])
        if qid not in responses:
            unattempted += 1
        elif responses[qid] == q["answer"]:
            correct += 1
            score += 4
        else:
            wrong += 1
            score -= 1

    return render_template(
        "result.html",
        score=score,
        correct=correct,
        wrong=wrong,
        unattempted=unattempted,
        total=len(questions)*4
    )

if __name__ == "__main__":
    app.run(debug=True)
