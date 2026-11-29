
from pathlib import Path
import joblib

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q

from .forms import RegisterForm
from .models import PredictionHistory


# ==========================================
# 1. ML MODEL CONFIGURATION
# ==========================================

MODEL_PATH = (
    Path(__file__).resolve().parent
    / 'ml'
    / 'model'
    / 'fake_news_pipeline.joblib'
)

_model = None


def load_ml_model():
    global _model

    if _model is None:

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f'ML model not found: {MODEL_PATH}'
            )

        _model = joblib.load(MODEL_PATH)

        print("TruthLens ML model loaded successfully!")
        print("Model classes:", _model.classes_)

    return _model


# ==========================================
# 2. HOME AND NEWS PREDICTION
# ==========================================

def home(request):

    context = {}

    if request.method == 'POST':

        news_text = request.POST.get(
            'news_text', ''
        ).strip()

        context['news_text'] = news_text

        # Validate input
        if len(news_text) < 20:

            context['error'] = (
                'Please enter at least 20 characters.'
            )

            return render(
                request,
                'detector/home.html',
                context
            )

        try:

            # Load trained ML pipeline
            model = load_ml_model()

            # Generate prediction
            prediction = model.predict(
                [news_text]
            )[0]

            # Map numeric labels
            if prediction == 0:

                result = 'Fake News'

            elif prediction == 1:

                result = 'Real News'

            else:

                raise ValueError(
                    f'Unexpected model class: {prediction}'
                )

            # Calculate confidence
            confidence = 0.0

            if hasattr(model, 'predict_proba'):

                probabilities = model.predict_proba(
                    [news_text]
                )[0]

                confidence = round(
                    float(max(probabilities)) * 100,
                    2
                )

            # Send prediction to HTML
            context['result'] = result
            context['confidence'] = confidence

        except Exception as e:

            print(
                "TRUTHLENS PREDICTION ERROR:",
                repr(e)
            )

            context['error'] = (
                f'Model prediction failed: {str(e)}'
            )

    return render(
        request,
        'detector/home.html',
        context
    )


# ==========================================
# 3. REGISTER
# ==========================================

def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Your TruthLens account has been created successfully!'
            )

            return redirect('dashboard')

        messages.error(
            request,
            'Please check the registration details and try again.'
        )

    else:

        form = RegisterForm()

    return render(
        request,
        'detector/register.html',
        {'form': form}
    )


# ==========================================
# 4. LOGIN
# ==========================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            messages.success(
                request,
                f'Welcome back, {user.username}!'
            )

            return redirect('dashboard')

        messages.error(
            request,
            'Invalid username or password. Please try again.'
        )

    else:

        form = AuthenticationForm()

    return render(
        request,
        'detector/login.html',
        {'form': form}
    )


# ==========================================
# 5. LOGOUT
# ==========================================

@login_required
@require_POST
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out successfully.'
    )

    return redirect('home')


# ==========================================
# 6. DASHBOARD
# ==========================================

@login_required
def dashboard(request):

    records = PredictionHistory.objects.filter(
        user=request.user
    ).order_by('-created_at')

    context = {
        'records': records,
        'total_predictions': records.count(),
    }

    return render(
        request,
        'detector/dashboard.html',
        context
    )


# ==========================================
# 7. USER PROFILE
# ==========================================

@login_required
def profile(request):

    return render(
        request,
        'detector/profile.html',
        {
            'user': request.user
        }
    )


# ==========================================
# 8. PREDICTION HISTORY
# ==========================================

@login_required
def history(request):

    search_query = request.GET.get(
        'q', ''
    ).strip()

    selected_filter = request.GET.get(
        'filter', 'ALL'
    ).upper()

    records = PredictionHistory.objects.filter(
        user=request.user
    )

    if search_query:

        records = records.filter(
            Q(news_text__icontains=search_query)
        )

    if selected_filter in [
        'REAL',
        'FAKE',
        'UNVERIFIED'
    ]:

        records = records.filter(
            prediction=selected_filter
        )

    records = records.order_by('-created_at')

    context = {
        'records': records,
        'search_query': search_query,
        'selected_filter': selected_filter,
        'total_predictions': records.count(),
    }

    return render(
        request,
        'detector/history.html',
        context
    )


# ==========================================
# 9. HISTORY DETAILS
# ==========================================

@login_required
def history_detail(request, prediction_id):

    record = get_object_or_404(
        PredictionHistory,
        prediction_id=prediction_id,
        user=request.user
    )

    return render(
        request,
        'detector/history_detail.html',
        {
            'record': record
        }
    )


# ==========================================
# 10. DELETE INDIVIDUAL HISTORY
# ==========================================

@login_required
@require_POST
def delete_history(request, prediction_id):

    record = get_object_or_404(
        PredictionHistory,
        prediction_id=prediction_id,
        user=request.user
    )

    record.delete()

    messages.success(
        request,
        'Prediction history deleted successfully.'
    )

    return redirect('history')


# ==========================================
# 11. CLEAR ALL HISTORY
# ==========================================

@login_required
@require_POST
def clear_history(request):

    PredictionHistory.objects.filter(
        user=request.user
    ).delete()

    messages.success(
        request,
        'All your prediction history has been cleared.'
    )

    return redirect('history')
