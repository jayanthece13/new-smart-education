from django.shortcuts import render,redirect
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import QuizResult

# Create your views here.


def home(request):
    return render(request, "home.html")

def material(request):
    return render(request, "material.html")

def quiz_page(request):
    return render(request, "quiz.html")

def progress_page(request):
    return render(request, "progress.html")

def community_page(request):
    return render(request, "community.html")
def materials_detail(request, branch, year):
    # Later, fetch syllabus from DB or files
    context = {
        "branch": branch.upper(),
        "year": year,
    }
    return render(request, "materials_detail.html", context)




# Hardcoded quiz questions
QUIZ_DATA = {
    "CSE": [
        {"question": "What does CPU stand for?", "options": ["Central Processing Unit", "Control Program Utility", "Compute Power Unit", "Central Process Utility"], "answer": "Central Processing Unit"},
        {"question": "Which data structure uses FIFO?", "options": ["Stack", "Queue", "Array", "Tree"], "answer": "Queue"},
        {"question": "Which language is used for AI development?", "options": ["Python", "C", "Java", "PHP"], "answer": "Python"},
        {"question": "What is the time complexity of binary search?", "options": ["O(n)", "O(log n)", "O(n^2)", "O(1)"], "answer": "O(log n)"},
        {"question": "Which database is NoSQL?", "options": ["MySQL", "PostgreSQL", "MongoDB", "Oracle"], "answer": "MongoDB"},
        {"question": "Which protocol is used for web communication?", "options": ["FTP", "SMTP", "HTTP", "SSH"], "answer": "HTTP"},
        {"question": "What does OOP stand for?", "options": ["Object Oriented Programming", "Only Object Processing", "Operating Oriented Protocol", "Open Online Processing"], "answer": "Object Oriented Programming"},
        {"question": "Which company developed Java?", "options": ["Microsoft", "Sun Microsystems", "IBM", "Apple"], "answer": "Sun Microsystems"},
        
        {"question": "Which sorting algorithm is fastest on average?", "options": ["Bubble Sort", "Quick Sort", "Selection Sort", "Insertion Sort"], "answer": "Quick Sort"},
        {
            "question": "Which language is considered the backbone of web development?",
            "options": ["C", "Python", "JavaScript", "Java"],
            "answer": "JavaScript"
        },
    ],
    "ECE": [
        {"question": "Which component stores charge?", "options": ["Resistor", "Inductor", "Capacitor", "Diode"], "answer": "Capacitor"},
        {"question": "What is the unit of resistance?", "options": ["Ohm", "Farad", "Henry", "Volt"], "answer": "Ohm"},
        {"question": "What is modulation used for?", "options": ["Noise reduction", "Signal transmission", "Power saving", "Filtering"], "answer": "Signal transmission"},
        {"question": "Which device converts AC to DC?", "options": ["Rectifier", "Amplifier", "Oscillator", "Filter"], "answer": "Rectifier"},
        {"question": "Which semiconductor device emits light?", "options": ["LED", "Diode", "BJT", "FET"], "answer": "LED"},
        {"question": "What is the speed of light?", "options": ["3x10^8 m/s", "1.5x10^6 m/s", "9.8 m/s^2", "10^5 m/s"], "answer": "3x10^8 m/s"},
        {"question": "Which law explains current division?", "options": ["Kirchhoff’s law", "Ohm’s law", "Faraday’s law", "Lenz’s law"], "answer": "Kirchhoff’s law"},
        {"question": "Which device amplifies signals?", "options": ["Resistor", "Capacitor", "Transistor", "Diode"], "answer": "Transistor"},
        {"question": "Which antenna is used in TV?", "options": ["Yagi-Uda", "Horn", "Dipole", "Parabolic"], "answer": "Yagi-Uda"},
        {"question": "What is the unit of frequency?", "options": ["Hertz", "Volt", "Watt", "Newton"], "answer": "Hertz"},
    ],
    "MECH": [
       {"question": "Which law is related to inertia?", "options": ["Newton’s First Law", "Newton’s Second Law", "Hooke’s Law", "Pascal’s Law"], "answer": "Newton’s First Law"},
        {"question": "What does CNC stand for?", "options": ["Computer Numerical Control", "Central Numeric Control", "Control Numeric Computer", "Central Network Control"], "answer": "Computer Numerical Control"},
        {"question": "Which cycle is used in IC engines?", "options": ["Otto cycle", "Carnot cycle", "Rankine cycle", "Brayton cycle"], "answer": "Otto cycle"},
        {"question": "Unit of power?", "options": ["Watt", "Joule", "Pascal", "Newton"], "answer": "Watt"},
        {"question": "Which law is used in hydraulic systems?", "options": ["Bernoulli’s law", "Pascal’s law", "Newton’s law", "Boyle’s law"], "answer": "Pascal’s law"},
        {"question": "Which welding uses electric arc?", "options": ["TIG", "MIG", "Arc welding", "Gas welding"], "answer": "Arc welding"},
        {"question": "What does CAD stand for?", "options": ["Computer Aided Design", "Central Auto Drawing", "Calculated Aided Design", "Computer Auto Design"], "answer": "Computer Aided Design"},
        {"question": "Which metal is used in aircraft?", "options": ["Aluminium", "Iron", "Copper", "Steel"], "answer": "Aluminium"},
        {"question": "Which is a rotary engine?", "options": ["Wankel engine", "Otto engine", "Diesel engine", "Stirling engine"], "answer": "Wankel engine"},
        {"question": "Which process improves hardness?", "options": ["Annealing", "Tempering", "Quenching", "Forging"], "answer": "Quenching"},
    
    ],
    "CIVIL": [
       {"question": "What does RCC stand for?", "options": ["Reinforced Cement Concrete", "Ready Concrete Cement", "Rapid Concrete Construction", "Rigid Cement Column"], "answer": "Reinforced Cement Concrete"},
        {"question": "Which cement is fast setting?", "options": ["Portland cement", "Rapid hardening cement", "Slag cement", "Fly ash cement"], "answer": "Rapid hardening cement"},
        {"question": "What is the unit of force?", "options": ["Newton", "Pascal", "Joule", "Watt"], "answer": "Newton"},
        {"question": "Which brick is strongest?", "options": ["1st class brick", "2nd class brick", "3rd class brick", "Fly ash brick"], "answer": "1st class brick"},
        {"question": "What does BIM stand for?", "options": ["Building Information Modeling", "Brick Information Method", "Bridge Internal Model", "Basic Infrastructure Mapping"], "answer": "Building Information Modeling"},
        {"question": "Which is the longest dam in India?", "options": ["Hirakud Dam", "Bhakra Dam", "Tehri Dam", "Sardar Sarovar Dam"], "answer": "Hirakud Dam"},
        {"question": "Which test is for cement strength?", "options": ["Compressive strength test", "Slump test", "Impact test", "Tensile test"], "answer": "Compressive strength test"},
        {"question": "Which foundation is shallow?", "options": ["Isolated footing", "Pile foundation", "Well foundation", "Caisson foundation"], "answer": "Isolated footing"},
        {"question": "Which is a non-destructive test?", "options": ["Rebound hammer test", "Compression test", "Tensile test", "Impact test"], "answer": "Rebound hammer test"},
        {"question": "What is the density of steel?", "options": ["7850 kg/m³", "5000 kg/m³", "2500 kg/m³", "10000 kg/m³"], "answer": "7850 kg/m³"},
    
    ]
}

# API to get quiz questions
def get_quiz(request):
    branch = request.GET.get("branch", "CSE")
    return JsonResponse({"status": "ok", "questions": QUIZ_DATA.get(branch, [])})

# API to store quiz result


@login_required(login_url='login')
def save_result(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        user = request.user
        branch = data.get("branch")
        score = data.get("score")
        


        # ⚡ Store in DB later (for now just print/log)
        QuizResult.objects.create(user=user, branch=branch, score=score)
        

        return JsonResponse({"status": "ok", "message": "Result saved"})
    return JsonResponse({"status": "error", "message": "Invalid request"})
def quiz_view(request):
    return render(request, "quiz.html")


def loginpage(request):
    page = 'login'
    context = {'page': page}

    # If already logged in, redirect home
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)  # ✅ FIXED

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            context['error'] = "Invalid username or password"

    return render(request, "login.html", context)

def register(request):
    page='register'
    form=UserCreationForm()
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user= form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            login(request,user)
            return redirect('home')
        else:
            error = "Invalid email or password"
            return render(request, "login.html", {'page': page,"error": error, 'form': form})
    else:
        form = UserCreationForm()

    
    return render(request, "login.html", {'page': page, 'form': form})

def logoutf(request):
    logout(request)
    return redirect('home')



from django.core.serializers.json import DjangoJSONEncoder
'''
@login_required(login_url='login')
def progress(request):
    results = QuizResult.objects.filter(user=request.user).order_by("created_at")
    # Prepare JSON data
    data = {
        "labels": [r.created_at.strftime("%b %d") for r in results],
        "scores": [r.score for r in results],
    }
    return render(request, "progress.html", {
        "results": results,
        "chart_data": json.dumps(data),
    })
'''


@login_required(login_url='login')
def progress(request):
    results = QuizResult.objects.filter(user=request.user).order_by("created_at")

    # Organize results branch-wise
    branches = {}
    for result in results:
        branch = result.branch
        if branch not in branches:
            branches[branch] = {"scores": [], "dates": []}
        branches[branch]["scores"].append(result.score)
        branches[branch]["dates"].append(result.created_at.strftime("%Y-%m-%d %H:%M"))

    context = {"branches": branches}
    return render(request, "progress.html", context)

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import QuizResult
from django.db.models import Avg, Max

@login_required(login_url='login')
def leaderboard(request):
    # Get all branches
    branches = QuizResult.objects.filter(user__isnull=False).values_list("branch", flat=True).distinct()

    leaderboard_data = {}

    for branch in branches:
        # For each branch, get users and their best scores
        branch_leaderboard = (
            QuizResult.objects.filter(branch=branch, user__isnull=False)
            .values("user__username")
            .annotate(best_score=Max("score"))
            .order_by("-best_score")[:10]  # top 10
        )
        leaderboard_data[branch] = branch_leaderboard

    return render(request, "leaderboard.html", {"leaderboard_data": leaderboard_data})
