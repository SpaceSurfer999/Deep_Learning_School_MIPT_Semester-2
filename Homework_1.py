import urlib.request



url = 'https://zenodo.org/record/1199620/files/SO_vectors_200.bin?download=1'
filename = 'SO_vectors_200.bin'
urlib.request.urlretrieve(url, filename)