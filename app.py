from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/hitung', methods=['POST'])
def hitung():
    try:
        jumlah_orang = int(request.form['jumlah_orang'])
        waktu_pelayanan = int(request.form['waktu_pelayanan'])

        hasil = []
        total_waktu = 0

        # simulasi antrian FIFO
        for i in range(1, jumlah_orang + 1):
            waktu_tunggu = total_waktu
            total_waktu += waktu_pelayanan

            hasil.append({
                'orang': i,
                'tunggu': waktu_tunggu,
                'selesai': total_waktu
            })

        return render_template(
            'index.html',
            hasil=hasil,
            total=total_waktu
        )

    except:
        return render_template('index.html', error="Input tidak valid")


if __name__ == '__main__':
    app.run(debug=True)