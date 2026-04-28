from flask import Flask, request, render_template
import os
import easyocr
import cv2

app = Flask(__name__)
# képek mentésének helye
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ocr olvasó inicializálása magyar és angol nyelvvel, GPU használata nélkül
reader = easyocr.Reader(['hu', 'en'], gpu=False)

# főoldal, ahol a formot és az eredményeket kezeljük
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # lekérjük a leírást és a feltöltött fájlt
        description = request.form.get('description')
        file = request.files['image']
        
        if file:
            # elmentjük a feltöltött képet a szerverre
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            # beolvasjuk a képet OpenCV-vel
            img = cv2.imread(filepath)

            # ocr olvasás a képen
            results = reader.readtext(img)

            # berajzoljuk a dobozokat a képre
            for (bbox, text, prob) in results:
                (tl, tr, br, bl) = bbox
                tl = (int(tl[0]), int(tl[1]))
                br = (int(br[0]), int(br[1]))
                cv2.rectangle(img, tl, br, (0, 255, 0), 2)

            # elmentjük a képet (dobozokkal)
            out_filename = 'ocr_' + file.filename
            out_filepath = os.path.join(app.config['UPLOAD_FOLDER'], out_filename)
            cv2.imwrite(out_filepath, img)

            # visszaadjuk a képet és a leírást
            return render_template('index.html', uploaded_image=out_filename, description=description)

    # GET kérés esetén csak a formot jelenítjük meg
    return render_template('index.html', uploaded_image=None)

# alkalmazás indítása
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)