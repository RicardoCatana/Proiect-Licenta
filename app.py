from flask import Flask, redirect, request, url_for
from database.select import get_average_results, get_stability_results
from src.benchmarking.run_experiment import run_selected_experiment
from web_helpers.experiment_helpers import (build_home_context,
    build_library_context, render_page, render_results_page)
from web_helpers.file_helpers import build_file_page_state, handle_decrypt_file, handle_encrypt_file
from web_helpers.message_helpers import build_message_page_state
from web_helpers.results_helpers import build_charts_page_context, build_ranking_page_context, build_results_page_context

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        input_file_size = request.form.get('input_file_size', 'all')
        repeats = int(request.form.get('repeats', 5))

        experiment_id = run_selected_experiment(input_file_size, repeats)

        return redirect(url_for(
            'home',
            experiment_id=experiment_id,
            success=1,
            input_file_size=input_file_size,
            repeats=repeats))

    return render_page(
        'home.html',
        'Acasă',
        'home',
        build_home_context(request.args))


@app.route('/libraries')
def libraries():
    return render_page(
        'libraries.html',
        'Biblioteci',
        'libraries',
        build_library_context(request.args))


@app.route('/average-results')
def average_results():
    return render_results_page(
        'average_results.html',
        'Rezultate medii benchmark',
        'average',
        build_results_page_context,
        get_average_results)


@app.route('/charts')
def charts():
    return render_results_page(
        'charts.html',
        'Grafice benchmark',
        'charts',
        build_charts_page_context,
        get_average_results)


@app.route('/ranking-results')
def ranking_results():
    return render_results_page(
        'ranking_results.html',
        'Clasament benchmark',
        'ranking',
        build_ranking_page_context,
        get_average_results)


@app.route('/stability-results')
def stability_results():
    return render_results_page(
        'stability_results.html',
        'Stabilitatea rezultatelor',
        'stability',
        build_results_page_context,
        get_stability_results)


@app.route('/encrypt-messages', methods=['GET', 'POST'])
def encrypt_messages():
    return render_page(
        'encrypt_messages.html',
        'Criptare mesaje',
        'encrypt_messages',
        build_message_page_state(request.method, request.form))


@app.route('/encrypt-files', methods=['GET'])
def encrypt_files():
    return render_page(
        'encrypt_files.html',
        'Criptare fișiere',
        'encrypt_files',
        build_file_page_state())


@app.route('/encrypt-files/encrypt', methods=['POST'])
def encrypt_files_action():
    response, error, page_state = handle_encrypt_file(request.form, request.files)
    if error:
        return render_page(
            'encrypt_files.html',
            'Criptare fișiere',
            'encrypt_files',
            page_state)
    return response


@app.route('/encrypt-files/decrypt', methods=['POST'])
def decrypt_files_action():
    response, error, page_state = handle_decrypt_file(request.form, request.files)
    if error:
        return render_page(
            'encrypt_files.html',
            'Criptare fișiere',
            'encrypt_files',
            page_state)
    return response


if __name__ == '__main__':
    app.run(debug=True)