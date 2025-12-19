import pandas as pd
import plotly.express as px
from django.shortcuts import render
from sklearn.linear_model import LinearRegression
from .forms import UploadFileForm


def analyze_data(request):
    chart_div = None
    results = None

    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            df = pd.read_csv(request.FILES['file'])

            # Припустимо, у файлі є колонки 'X' та 'Y'
            # Задача Data Mining: Побудова моделі лінійної регресії
            if 'X' in df.columns and 'Y' in df.columns:
                X = df[['X']].values
                y = df['Y'].values

                model = LinearRegression().fit(X, y)
                df['prediction'] = model.predict(X)

                # Коефіцієнт детермінації (наскільки точна модель)
                r_sq = model.score(X, y)
                results = f"Коефіцієнт детермінації ($R^2$): {r_sq:.4f}"

                # Візуалізація через Plotly
                fig = px.scatter(df, x='X', y='Y', title="Аналіз залежності")
                fig.add_traces(px.line(df, x='X', y='prediction').data)
                chart_div = fig.to_html(full_html=False)
    else:
        form = UploadFileForm()

    return render(request, 'upload.html', {
        'form': form,
        'chart_div': chart_div,
        'results': results
    })