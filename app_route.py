# ── app.py içine eklenecek route ──────────────────
# if __name__ == '__main__': bloğundan ÖNCE ekle

@app.route('/guide')
def guide():
    return render_template('guide.html')
