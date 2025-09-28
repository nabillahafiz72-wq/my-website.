from flask import Flask,render_template

app=Flask(__name__)



@app.route('/')
def index():
    return render_template('index.html',title="Halaman home",isi="Selamat Datang di Website Saya")

@app.route('/about')
def about():
   return render_template('about.html',title="About me",isi="Perkenalkan nama saya Nabilla Hafiz, saya seorang pelajar di SMK NEGERI 1 Karang Baru, saya berasal dari aceh tamiang, Aceh. saya suka membaca buku, menggambar, dan menyanyi. saya anak pertama dari 4 bersaudara.saya sekolah TK di TK Bhayangkari, SD di SDN 2 Karang bundar, SMP di SMP IT syuhada, dan sekarang saya bersekolah di SMK NEGERI 1 Karang Baru. saya ingin menjadi seorang CEO yang  sukses di masa depan.")

@app.route('/projects')
def projects():
    my_projects = [
        {
            "title": "bootstrap site",
            "img": "images/img11.png",
            "link": "https://nabillahafiz72-wq.github.io/my-bootstrap-site./"
        },
        {
            "title": "flask",
            "img": "images/img12.png",
            "link": "https://github.com/nabillahafiz72-wq/belajar-flask-hari-pertama"
        }
    ]
    return render_template('my_project.html',title="my project",projects=my_projects)
if __name__ == '__main__':
    app.run(debug=True) 