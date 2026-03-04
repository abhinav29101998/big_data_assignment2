# Question 1
# k-grams and Jaccard similarity
 
# read documents
def read_file(filename):
    with open(filename,'r') as f:
        return f.read().strip()

D1 = read_file("D1.txt")
D2 = read_file("D2.txt")
D3 = read_file("D3.txt")
D4 = read_file("D4.txt")

docs = [D1, D2, D3, D4]

print("D1:",D1)
print("D2:",D2)
print("D3:",D3)
print("D4:",D4)


# character k-grams
def char_kgrams(text,k):

    grams=set()

    for i in range(len(text)-k+1):

        gram=text[i:i+k]

        grams.add(gram)

    return grams


# character 2-grams
char2_D1 = char_kgrams(D1,2)
char2_D2 = char_kgrams(D2,2)
char2_D3 = char_kgrams(D3,2)
char2_D4 = char_kgrams(D4,2)

print("D1 2-grams:", char2_D1)
print("D2 2-grams:", char2_D2)
print("D3 2-grams:", char2_D3)
print("D4 2-grams:", char2_D4)


# character 3-grams
char3_D1 = char_kgrams(D1,3)
char3_D2 = char_kgrams(D2,3)
char3_D3 = char_kgrams(D3,3)
char3_D4 = char_kgrams(D4,3)

print("D1 3-grams:", char3_D1)
print("D2 3-grams:", char3_D2)
print("D3 3-grams:", char3_D3)
print("D4 3-grams:", char3_D4)


# word k-grams
def word_kgrams(text,k):

    words = text.split()
    grams = set()

    for i in range(len(words)-k+1):

        gram = " ".join(words[i:i+k])
        grams.add(gram)

    return grams


word2_D1 = word_kgrams(D1,2)
word2_D2 = word_kgrams(D2,2)
word2_D3 = word_kgrams(D3,2)
word2_D4 = word_kgrams(D4,2)

print("D1 word 2-grams:", word2_D1)
print("D2 word 2-grams:", word2_D2)
print("D3 word 2-grams:", word2_D3)
print("D4 word 2-grams:", word2_D4)


# jaccard similarity
def jaccard(a,b):

    return len(a.intersection(b)) / len(a.union(b))


print("\nJaccard Similarity (Character 2-grams)")

print("D1-D2:", jaccard(char2_D1,char2_D2))
print("D1-D3:", jaccard(char2_D1,char2_D3))
print("D1-D4:", jaccard(char2_D1,char2_D4))
print("D2-D3:", jaccard(char2_D2,char2_D3))
print("D2-D4:", jaccard(char2_D2,char2_D4))
print("D3-D4:", jaccard(char2_D3,char2_D4))


print("\nJaccard Similarity (Character 3-grams)")

print("D1-D2:", jaccard(char3_D1,char3_D2))
print("D1-D3:", jaccard(char3_D1,char3_D3))
print("D1-D4:", jaccard(char3_D1,char3_D4))
print("D2-D3:", jaccard(char3_D2,char3_D3))
print("D2-D4:", jaccard(char3_D2,char3_D4))
print("D3-D4:", jaccard(char3_D3,char3_D4))


print("\nJaccard Similarity (Word 2-grams)")

print("D1-D2:", jaccard(word2_D1,word2_D2))
print("D1-D3:", jaccard(word2_D1,word2_D3))
print("D1-D4:", jaccard(word2_D1,word2_D4))
print("D2-D3:", jaccard(word2_D2,word2_D3))
print("D2-D4:", jaccard(word2_D2,word2_D4))
print("D3-D4:", jaccard(word2_D3,word2_D4))

 
# Question 2
# MinHash signatures
 

import random

m = 10007

def generate_hash_functions(t):

    funcs = []

    for i in range(t):

        a = random.randint(1,m-1)
        b = random.randint(0,m-1)

        funcs.append((a,b))

    return funcs


def gram_to_int(gram):

    return abs(hash(gram))


def minhash_signature(grams,hash_funcs):

    signature = []

    gram_values = [gram_to_int(g) for g in grams]

    for (a,b) in hash_funcs:

        min_hash = float('inf')

        for g in gram_values:

            h = (a*g + b) % m

            if h < min_hash:

                min_hash = h

        signature.append(min_hash)

    return signature


def signature_similarity(sig1,sig2):

    count = 0

    for i in range(len(sig1)):

        if sig1[i] == sig2[i]:

            count += 1

    return count/len(sig1)


# experiment with different t values
t_values = [20,60,150,300,600]

for t in t_values:

    hash_funcs = generate_hash_functions(t)

    sig1 = minhash_signature(char3_D1,hash_funcs)
    sig2 = minhash_signature(char3_D2,hash_funcs)

    sim = signature_similarity(sig1,sig2)

    print("t =",t,"Estimated similarity =",sim)
 
# Question 3
# LSH probability
 

def lsh_probability(s,b,r):

    return 1 - (1 - s**b)**r


b = 20
r = 8

print("\nLSH Probabilities")

pairs = [
("D1-D2", jaccard(char3_D1,char3_D2)),
("D1-D3", jaccard(char3_D1,char3_D3)),
("D1-D4", jaccard(char3_D1,char3_D4)),
("D2-D3", jaccard(char3_D2,char3_D3)),
("D2-D4", jaccard(char3_D2,char3_D4)),
("D3-D4", jaccard(char3_D3,char3_D4))
]

for name,s in pairs:

    print(name,"Probability:", lsh_probability(s,b,r))


# Question 4
# MinHash on MovieLens dataset
 

user_movies = {}

with open("u.data") as f:

    for line in f:

        user,movie,rating,time = line.split()

        user = int(user)
        movie = int(movie)

        if user not in user_movies:
            user_movies[user] = set()

        user_movies[user].add(movie)

users = list(user_movies.keys())

print("\nTotal users:",len(users))


# exact similar pairs
exact_pairs = set()

for i in range(len(users)):

    for j in range(i+1,len(users)):

        u1 = users[i]
        u2 = users[j]

        sim = jaccard(user_movies[u1],user_movies[u2])

        if sim >= 0.5:

            exact_pairs.add((u1,u2))
 
# Question 5
# LSH on MovieLens dataset
 

def lsh(signatures,b,r):

    candidate_pairs = set()

    for band in range(b):

        buckets = {}

        for user in signatures:

            sig = signatures[user]

            start = band*r
            end = start+r

            band_sig = tuple(sig[start:end])

            if band_sig not in buckets:
                buckets[band_sig] = []

            buckets[band_sig].append(user)

        for users_list in buckets.values():

            if len(users_list) > 1:

                for i in range(len(users_list)):
                    for j in range(i+1,len(users_list)):

                        candidate_pairs.add((users_list[i],users_list[j]))

    return candidate_pairs


configs = [
(50,5,10),
(100,5,20),
(200,5,40),
(200,10,20)
]


for t,r,b in configs:

    fp_total = 0
    fn_total = 0

    for run in range(5):

        hash_funcs = generate_hash_functions(t)

        signatures = {}

        for user in user_movies:

            signatures[user] = minhash_signature(user_movies[user],hash_funcs)

        candidates = lsh(signatures,b,r)

        approx_pairs = set()

        for u1,u2 in candidates:

            sim = signature_similarity(signatures[u1],signatures[u2])

            if sim >= 0.6:

                approx_pairs.add((u1,u2))

        false_positive = approx_pairs - exact_pairs
        false_negative = exact_pairs - approx_pairs

        fp_total += len(false_positive)
        fn_total += len(false_negative)

    print("\nConfiguration: t =",t," r =",r," b =",b)

    print("Average False Positives:", fp_total/5)
    print("Average False Negatives:", fn_total/5)