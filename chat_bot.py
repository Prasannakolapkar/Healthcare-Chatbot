# import re
# import pandas as pd
# import pyttsx3
# from sklearn import preprocessing
# from sklearn.tree import DecisionTreeClassifier,_tree
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.model_selection import cross_val_score
# from sklearn.svm import SVC
# import csv
# import warnings
# warnings.filterwarnings("ignore", category=DeprecationWarning)


# training = pd.read_csv('Data/Training.csv')
# testing= pd.read_csv('Data/Testing.csv')
# cols= training.columns
# cols= cols[:-1]
# x = training[cols]
# y = training['prognosis']
# y1= y


# reduced_data = training.groupby(training['prognosis']).max()

# #mapping strings to numbers
# le = preprocessing.LabelEncoder()
# le.fit(y)
# y = le.transform(y)


# x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)
# testx    = testing[cols]
# testy    = testing['prognosis']  
# testy    = le.transform(testy)


# clf1  = DecisionTreeClassifier()
# clf = clf1.fit(x_train,y_train)
# # print(clf.score(x_train,y_train))
# # print ("cross result========")
# scores = cross_val_score(clf, x_test, y_test, cv=3)
# # print (scores)
# print (scores.mean())


# model=SVC()
# model.fit(x_train,y_train)
# print("for svm: ")
# print(model.score(x_test,y_test))

# importances = clf.feature_importances_
# indices = np.argsort(importances)[::-1]
# features = cols

# def readn(nstr):
#     engine = pyttsx3.init()

#     engine.setProperty('voice', "english+f5")
#     engine.setProperty('rate', 130)

#     engine.say(nstr)
#     engine.runAndWait()
#     engine.stop()


# severityDictionary=dict()
# description_list = dict()
# precautionDictionary=dict()

# symptoms_dict = {}

# for index, symptom in enumerate(x):
#        symptoms_dict[symptom] = index
# def calc_condition(exp,days):
#     sum=0
#     for item in exp:
#          sum=sum+severityDictionary[item]
#     if((sum*days)/(len(exp)+1)>13):
#         print("You should take the consultation from doctor. ")
#     else:
#         print("It might not be that bad but you should take precautions.")


# def getDescription():
#     global description_list
#     with open('MasterData/symptom_Description.csv') as csv_file:
#         csv_reader = csv.reader(csv_file, delimiter=',')
#         line_count = 0
#         for row in csv_reader:
#             _description={row[0]:row[1]}
#             description_list.update(_description)




# def getSeverityDict():
#     global severityDictionary
#     with open('MasterData/symptom_severity.csv') as csv_file:

#         csv_reader = csv.reader(csv_file, delimiter=',')
#         line_count = 0
#         try:
#             for row in csv_reader:
#                 _diction={row[0]:int(row[1])}
#                 severityDictionary.update(_diction)
#         except:
#             pass


# def getprecautionDict():
#     global precautionDictionary
#     with open('MasterData/symptom_precaution.csv') as csv_file:

#         csv_reader = csv.reader(csv_file, delimiter=',')
#         line_count = 0
#         for row in csv_reader:
#             _prec={row[0]:[row[1],row[2],row[3],row[4]]}
#             precautionDictionary.update(_prec)


# def getInfo():
#     print("-----------------------------------HealthCare ChatBot-----------------------------------")
#     print("\nYour Name? \t\t\t\t",end="->")
#     name=input("")
#     print("Hello, ",name)

# def check_pattern(dis_list,inp):
#     pred_list=[]
#     inp=inp.replace(' ','_')
#     patt = f"{inp}"
#     regexp = re.compile(patt)
#     pred_list=[item for item in dis_list if regexp.search(item)]
#     if(len(pred_list)>0):
#         return 1,pred_list
#     else:
#         return 0,[]
# def sec_predict(symptoms_exp):
#     df = pd.read_csv('Data/Training.csv')
#     X = df.iloc[:, :-1]
#     y = df['prognosis']
#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=20)
#     rf_clf = DecisionTreeClassifier()
#     rf_clf.fit(X_train, y_train)

#     symptoms_dict = {symptom: index for index, symptom in enumerate(X)}
#     input_vector = np.zeros(len(symptoms_dict))
#     for item in symptoms_exp:
#       input_vector[[symptoms_dict[item]]] = 1

#     return rf_clf.predict([input_vector])


# def print_disease(node):
#     node = node[0]
#     val  = node.nonzero() 
#     disease = le.inverse_transform(val[0])
#     return list(map(lambda x:x.strip(),list(disease)))

# def tree_to_code(tree, feature_names):
#     tree_ = tree.tree_
#     feature_name = [
#         feature_names[i] if i != _tree.TREE_UNDEFINED else "undefined!"
#         for i in tree_.feature
#     ]

#     chk_dis=",".join(feature_names).split(",")
#     symptoms_present = []

#     while True:

#         print("\nEnter the symptom you are experiencing  \t\t",end="->")
#         disease_input = input("")
#         conf,cnf_dis=check_pattern(chk_dis,disease_input)
#         if conf==1:
#             print("searches related to input: ")
#             for num,it in enumerate(cnf_dis):
#                 print(num,")",it)
#             if num!=0:
#                 print(f"Select the one you meant (0 - {num}):  ", end="")
#                 conf_inp = int(input(""))
#             else:
#                 conf_inp=0

#             disease_input=cnf_dis[conf_inp]
#             break
#             # print("Did you mean: ",cnf_dis,"?(yes/no) :",end="")
#             # conf_inp = input("")
#             # if(conf_inp=="yes"):
#             #     break
#         else:
#             print("Enter valid symptom.")

#     while True:
#         try:
#             num_days=int(input("Okay. From how many days ? : "))
#             break
#         except:
#             print("Enter valid input.")
#     def recurse(node, depth):
#         indent = "  " * depth
#         if tree_.feature[node] != _tree.TREE_UNDEFINED:
#             name = feature_name[node]
#             threshold = tree_.threshold[node]

#             if name == disease_input:
#                 val = 1
#             else:
#                 val = 0
#             if  val <= threshold:
#                 recurse(tree_.children_left[node], depth + 1)
#             else:
#                 symptoms_present.append(name)
#                 recurse(tree_.children_right[node], depth + 1)
#         else:
#             present_disease = print_disease(tree_.value[node])
#             # print( "You may have " +  present_disease )
#             red_cols = reduced_data.columns 
#             symptoms_given = red_cols[reduced_data.loc[present_disease].values[0].nonzero()]
#             # dis_list=list(symptoms_present)
#             # if len(dis_list)!=0:
#             #     print("symptoms present  " + str(list(symptoms_present)))
#             # print("symptoms given "  +  str(list(symptoms_given)) )
#             print("Are you experiencing any ")
#             symptoms_exp=[]
#             for syms in list(symptoms_given):
#                 inp=""
#                 print(syms,"? : ",end='')
#                 while True:
#                     inp=input("")
#                     if(inp=="yes" or inp=="no"):
#                         break
#                     else:
#                         print("provide proper answers i.e. (yes/no) : ",end="")
#                 if(inp=="yes"):
#                     symptoms_exp.append(syms)

#             second_prediction=sec_predict(symptoms_exp)
#             # print(second_prediction)
#             calc_condition(symptoms_exp,num_days)
#             if(present_disease[0]==second_prediction[0]):
#                 print("You may have ", present_disease[0])
#                 print(description_list[present_disease[0]])

#                 # readn(f"You may have {present_disease[0]}")
#                 # readn(f"{description_list[present_disease[0]]}")

#             else:
#                 print("You may have ", present_disease[0], "or ", second_prediction[0])
#                 print(description_list[present_disease[0]])
#                 print(description_list[second_prediction[0]])

#             # print(description_list[present_disease[0]])
#             precution_list=precautionDictionary[present_disease[0]]
#             print("Take following measures : ")
#             for  i,j in enumerate(precution_list):
#                 print(i+1,")",j)

#             # confidence_level = (1.0*len(symptoms_present))/len(symptoms_given)
#             # print("confidence level is " + str(confidence_level))

#     recurse(0, 1)
# getSeverityDict()
# getDescription()
# getprecautionDict()
# getInfo()
# tree_to_code(clf,cols)
# print("----------------------------------------------------------------------------------------")


# chat_bot.py  (modified)
import re
import pandas as pd
import pyttsx3
from sklearn import preprocessing
from sklearn.tree import DecisionTreeClassifier, _tree
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.model_selection import cross_val_score
from sklearn.svm import SVC
import csv
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)


# -----------------------
# Data load + model train
# -----------------------
training = pd.read_csv('Data/Training.csv')
testing = pd.read_csv('Data/Testing.csv')
cols = training.columns
cols = cols[:-1]
x = training[cols]
y = training['prognosis']
y1 = y.copy()

# reduced_data used by tree_to_code
reduced_data = training.groupby(training['prognosis']).max()

# mapping strings to numbers
le = preprocessing.LabelEncoder()
le.fit(y)
y_encoded = le.transform(y)

x_train, x_test, y_train, y_test = train_test_split(x, y_encoded, test_size=0.33, random_state=42)
testx = testing[cols]
testy = testing['prognosis']
testy_encoded = le.transform(testy)

clf1 = DecisionTreeClassifier()
clf = clf1.fit(x_train, y_train)
# Perform cross-validation on the training set (use y_train here)
scores = cross_val_score(clf, x_train, y_train, cv=3)
print("Cross-validation scores:", scores)
print("Average CV accuracy:", scores.mean())


model = SVC()
model.fit(x_train, y_train)
print("SVM score:", model.score(x_test, y_test))

importances = clf.feature_importances_
indices = np.argsort(importances)[::-1]
features = cols

# mapping column -> index (used to build input vectors)
symptoms_dict = {}
for index, symptom in enumerate(x):
    symptoms_dict[symptom] = index


# -----------------------
# helpers that read CSVs
# -----------------------
def readn(nstr):
    engine = pyttsx3.init()
    engine.setProperty('voice', "english+f5")
    engine.setProperty('rate', 130)
    engine.say(nstr)
    engine.runAndWait()
    engine.stop()


severityDictionary = dict()
description_list = dict()
precautionDictionary = dict()


def getDescription():
    global description_list
    with open('MasterData/symptom_Description.csv') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        for row in csv_reader:
            if len(row) >= 2:
                description_list[row[0]] = row[1]


def getSeverityDict():
    global severityDictionary
    with open('MasterData/symptom_severity.csv') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        try:
            for row in csv_reader:
                if len(row) >= 2:
                    severityDictionary[row[0]] = int(row[1])
        except:
            pass


def getprecautionDict():
    global precautionDictionary
    with open('MasterData/symptom_precaution.csv') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        for row in csv_reader:
            if len(row) >= 5:
                precautionDictionary[row[0]] = [row[1], row[2], row[3], row[4]]


# -----------------------
# Secondary predictor (used by original code)
# -----------------------
def sec_predict(symptoms_exp):
    """
    A second DecisionTreeClassifier trained inside this function
    (same as original file). It predicts a disease name (string).
    """
    df = pd.read_csv('Data/Training.csv')
    X = df.iloc[:, :-1]
    y = df['prognosis']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=20)
    rf_clf = DecisionTreeClassifier()
    rf_clf.fit(X_train, y_train)

    symptoms_dict_local = {symptom: index for index, symptom in enumerate(X)}
    input_vector = np.zeros(len(symptoms_dict_local))
    for item in symptoms_exp:
        if item in symptoms_dict_local:
            input_vector[symptoms_dict_local[item]] = 1

    return rf_clf.predict([input_vector])


# -----------------------
# Utility: convert symptom list -> input vector
# -----------------------
def symptoms_to_vector(symptoms_exp):
    """
    Convert a list of symptom keys (matching columns in training.csv) to a 0/1 vector.
    symptoms_exp: list of strings (e.g. ['fever', 'cough'] or ['skin_rash'])
    """
    vec = np.zeros(len(symptoms_dict))
    for item in symptoms_exp:
        if item in symptoms_dict:
            vec[symptoms_dict[item]] = 1
        else:
            # try normalized forms: replace spaces with underscore
            alt = item.strip().replace(' ', '_')
            if alt in symptoms_dict:
                vec[symptoms_dict[alt]] = 1
            else:
                # try lowercase/strip/other variants
                alt2 = item.strip().lower().replace(' ', '_')
                if alt2 in symptoms_dict:
                    vec[symptoms_dict[alt2]] = 1
                else:
                    # ignore unknown symptom
                    pass
    return vec


# -----------------------
# Core: structured prediction function
# -----------------------
def predict_from_symptoms(symptoms_list, days=None):
    """
    symptoms_list: list of symptom keys (should match Data columns, e.g. 'fever' or 'skin_rash')
    days: optional integer (number of days)
    Returns a dict: {disease, second_prediction, description, precautions, severity_msg}
    """
    if not symptoms_list or len(symptoms_list) == 0:
        raise ValueError("No symptoms provided")

    # build vector and predict with main DecisionTree clf
    vec = symptoms_to_vector(symptoms_list)
    pred_num = clf.predict([vec])[0]  # numeric label
    disease = le.inverse_transform([pred_num])[0]

    # second prediction (string) from sec_predict (may help if ambiguous)
    try:
        second_pred = sec_predict(symptoms_list)
        if isinstance(second_pred, (list, np.ndarray)):
            second_pred = second_pred[0]
    except Exception:
        second_pred = None

    # description and precautions
    desc = description_list.get(disease, "")
    prec = precautionDictionary.get(disease, [])

    # severity calculation (same logic as original calc_condition)
    severity_msg = ""
    if days is not None:
        total = sum(severityDictionary.get(s, 0) for s in symptoms_list)
        if ((total * days) / (len(symptoms_list) + 1) > 13):
            severity_msg = "You should take consultation from a doctor."
        else:
            severity_msg = "It might not be very severe but take precautions."

    return {
        "disease": disease,
        "second_prediction": second_pred,
        "description": desc,
        "precautions": prec,
        "severity_msg": severity_msg
    }


# -----------------------
# Natural-language parser -> tries to extract symptoms and days from a free-text message
# -----------------------
def extract_symptoms_from_text(text):
    """
    Tries to extract symptoms and days from a user message.
    Returns (symptoms_list, days)
    - symptoms_list: list of keys that match columns of training.csv
    - days: integer or None
    Heuristic-based: searches for known symptom phrases inside the message.
    """
    text_low = (text or "").lower()

    # extract days if present like "3 days" or "2 day"
    days = None
    m = re.search(r'(\d+)\s*(?:day|days)', text_low)
    if m:
        try:
            days = int(m.group(1))
        except:
            days = None

    # build normalized mapping: "skin rash" -> "skin_rash" (original column)
    norm_map = {sym.lower().replace('_', ' '): sym for sym in symptoms_dict.keys()}

    found = []
    # look for phrases in the normalized text
    for norm, orig in norm_map.items():
        if norm in text_low:
            found.append(orig)

    # If not found, attempt to split by commas/and and fuzzy match words
    if not found:
        parts = re.split(r',| and |/|;|\n', text_low)
        for p in parts:
            p = p.strip()
            if not p:
                continue
            for norm, orig in norm_map.items():
                if p in norm or norm in p:
                    found.append(orig)
                    break

    # Remove duplicates while preserving order
    found = list(dict.fromkeys(found))

    return found, days


# -----------------------
# The function used by Flask / bot_api: accepts free-text and returns a friendly string
# -----------------------
def predict_disease(message: str) -> str:
    """
    message: either free text like:
       - "I have fever and cough for 3 days"
       - "fever, cough"
       - "['fever','cough']"
    Returns a human-readable string result (no prints, no input())
    """
    # Try simple JSON-like list parsing
    if isinstance(message, (list, tuple)):
        symptoms, days = message, None
    else:
        txt = str(message).strip()
        # if user sends comma-separated list like "fever, cough"
        if txt.startswith('[') and txt.endswith(']'):
            # try to eval safely simple list of strings
            try:
                parsed = eval(txt, {}, {})
                if isinstance(parsed, (list, tuple)):
                    symptoms = [str(s).strip() for s in parsed]
                    days = None
                else:
                    symptoms, days = extract_symptoms_from_text(txt)
            except Exception:
                symptoms, days = extract_symptoms_from_text(txt)
        elif ',' in txt and len(txt) < 200:  # heuristic: treat as CSV if short
            parts = [p.strip() for p in txt.split(',') if p.strip()]
            symptoms = parts
            # maybe user appended "for 3 days" at end
            # remove trailing "for X days" if present from last part
            last = symptoms[-1]
            m = re.search(r'(.*?)\s*(\d+)\s*(?:day|days)\b', last)
            if m:
                symptoms[-1] = m.group(1).strip()
                try:
                    days = int(m.group(2))
                except:
                    days = None
            else:
                days = None
        else:
            # fallback: try to extract by searching for known symptom phrases
            symptoms, days = extract_symptoms_from_text(txt)

    # validate
    if not symptoms or len(symptoms) == 0:
        return ("I couldn't detect any known symptoms in your message. "
                "Please send symptoms separated by commas, e.g. \"fever, cough\" "
                "or a sentence like \"I have fever and cough for 3 days.\"")

    # run prediction
    try:
        res = predict_from_symptoms(symptoms, days)
    except Exception as e:
        return f"Error during prediction: {e}"

    # build a friendly reply
    lines = []
    lines.append(f"You may have: {res['disease']}")
    if res.get('second_prediction'):
        lines.append(f"Another possible diagnosis: {res['second_prediction']}")
    if res.get('severity_msg'):
        lines.append(res['severity_msg'])
    if res.get('description'):
        lines.append("\nDescription:\n" + res['description'])
    if res.get('precautions'):
        lines.append("\nPrecautions:")
        for i, p in enumerate(res['precautions'], start=1):
            lines.append(f"{i}) {p}")
    return "\n".join(lines)


# -----------------------
# INITIALIZE (Load CSV lookups)
# -----------------------
# run these at import-time so the module is ready
getSeverityDict()
getDescription()
getprecautionDict()


# -----------------------
# Preserve original CLI behavior when run directly
# -----------------------
def getInfo():
    print("-----------------------------------HealthCare ChatBot-----------------------------------")
    print("\nYour Name? \t\t\t\t", end="->")
    name = input("")
    print("Hello, ", name)


def check_pattern(dis_list, inp):
    pred_list = []
    inp = inp.replace(' ', '_')
    patt = f"{inp}"
    regexp = re.compile(patt)
    pred_list = [item for item in dis_list if regexp.search(item)]
    if len(pred_list) > 0:
        return 1, pred_list
    else:
        return 0, []


def print_disease(node):
    node = node[0]
    val = node.nonzero()
    disease = le.inverse_transform(val[0])
    return list(map(lambda x: x.strip(), list(disease)))


def tree_to_code(tree, feature_names):
    tree_ = tree.tree_
    feature_name = [
        feature_names[i] if i != _tree.TREE_UNDEFINED else "undefined!"
        for i in tree_.feature
    ]

    chk_dis = ",".join(feature_names).split(",")
    symptoms_present = []

    while True:
        print("\nEnter the symptom you are experiencing  \t\t", end="->")
        disease_input = input("")
        conf, cnf_dis = check_pattern(chk_dis, disease_input)
        if conf == 1:
            print("searches related to input: ")
            for num, it in enumerate(cnf_dis):
                print(num, ")", it)
            if num != 0:
                print(f"Select the one you meant (0 - {num}):  ", end="")
                conf_inp = int(input(""))
            else:
                conf_inp = 0

            disease_input = cnf_dis[conf_inp]
            break
        else:
            print("Enter valid symptom.")

    while True:
        try:
            num_days = int(input("Okay. From how many days ? : "))
            break
        except:
            print("Enter valid input.")

    def recurse(node, depth):
        indent = "  " * depth
        if tree_.feature[node] != _tree.TREE_UNDEFINED:
            name = feature_name[node]
            threshold = tree_.threshold[node]

            if name == disease_input:
                val = 1
            else:
                val = 0
            if val <= threshold:
                recurse(tree_.children_left[node], depth + 1)
            else:
                symptoms_present.append(name)
                recurse(tree_.children_right[node], depth + 1)
        else:
            present_disease = print_disease(tree_.value[node])
            red_cols = reduced_data.columns
            symptoms_given = red_cols[reduced_data.loc[present_disease].values[0].nonzero()]
            print("Are you experiencing any ")
            symptoms_exp = []
            for syms in list(symptoms_given):
                inp = ""
                print(syms, "? : ", end='')
                while True:
                    inp = input("")
                    if (inp == "yes" or inp == "no"):
                        break
                    else:
                        print("provide proper answers i.e. (yes/no) : ", end="")
                if (inp == "yes"):
                    symptoms_exp.append(syms)

            second_prediction = sec_predict(symptoms_exp)
            calc_condition(symptoms_exp, num_days)
            if (present_disease[0] == second_prediction[0]):
                print("You may have ", present_disease[0])
                print(description_list[present_disease[0]])
            else:
                print("You may have ", present_disease[0], "or ", second_prediction[0])
                print(description_list[present_disease[0]])
                print(description_list[second_prediction[0]])
            precution_list = precautionDictionary[present_disease[0]]
            print("Take following measures : ")
            for i, j in enumerate(precution_list):
                print(i + 1, ")", j)

    recurse(0, 1)


if __name__ == '__main__':
    # run original interactive CLI only when the user executes this script directly
    getInfo()
    tree_to_code(clf, cols)
    print("----------------------------------------------------------------------------------------")
