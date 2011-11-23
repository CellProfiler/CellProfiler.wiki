import sys
import xml.parsers.expat
import urllib2
import os

page = {}
dest = ''

def start_element(name, attrs):
    global page, dest
    if name == 'page':
        page = {}
    dest = name
    page[dest] = [attrs, '']

def end_element(name):
    if name == 'page':
        print page['title'][1].strip()
        open(page['title'][1].strip() + ".mediawiki", 'w').write(page['text'][1].strip())

def char_data(data):
    global page, dest
    page[dest][1] = page[dest][1] + data

for f in sys.argv[1:]:
    parser = xml.parsers.expat.ParserCreate()
    parser.returns_unicode = False
    parser.StartElementHandler = start_element
    parser.EndElementHandler = end_element
    parser.CharacterDataHandler = char_data
    parser.ParseFile(open(f))
