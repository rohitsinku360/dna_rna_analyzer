import requests
def fetch_fasta(accession, start=None, stop=None):
    url="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nucleotide&id=" + accession + "&rettype=fasta&retmode=text"
    if start is not None and stop is not None:
        url=url + "&seq_start=" + str(start) + "&seq_stop=" + str(stop)
    data=requests.get(url).text
    return data