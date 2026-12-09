import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from PIL import Image, ImageTk
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import warnings
warnings.filterwarnings('ignore')

root = tk.Tk()
root.title("Food Nutrition Analyzer")
root.geometry("900x700")
root.configure(bg="#e8f1f2")

try:
    banner_img = Image.open("banner.jpg")  
    banner_img = banner_img.resize((900, 150))
    banner_photo = ImageTk.PhotoImage(banner_img)
    banner_label = tk.Label(root, image=banner_photo)
    banner_label.image = banner_photo
    banner_label.pack()
except Exception:
    title_lbl = tk.Label(root, text="Food Nutrition Analyzer", font=("Arial Rounded MT Bold", 22),
                         bg="#6bbf59", fg="white", width=900, height=2)
    title_lbl.pack()

df = None
df_scaled = None
numeric_cols = None

def upload_dataset():
    global df, df_scaled, numeric_cols
    file_path = filedialog.askopenfilename(filetypes=[("CSV or Excel files", "*.csv *.xlsx *.xls")])
    if not file_path:
        return
    try:
        if file_path.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(file_path)
        else:
            df = pd.read_csv(file_path)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load file:\n{e}")
        return

    df.columns = df.columns.str.strip().str.lower().str.replace('[^a-z0-9_]+', '_', regex=True)
    keep = ['name', 'serving_size', 'calories', 'protein', 'fat', 'carbohydrate', 'fiber', 'sugars', 'sodium']
    keep_existing = [c for c in keep if c in df.columns]
    df = df[keep_existing].copy()

    def clean_numeric_series(s):
        s_str = s.astype(str).str.strip().str.replace(',', '', regex=False)
        s_str = s_str.str.replace(r'(?i)\b(g|mg|kcal|kj|cal|%|grams|serving)\b', '', regex=True)
        s_str = s_str.str.replace(r'[^0-9\.\-]', '', regex=True)
        return pd.to_numeric(s_str, errors='coerce')

    numeric_cols = [c for c in keep_existing if c not in ['name','serving_size']]
    for col in numeric_cols:
        df[col] = clean_numeric_series(df[col])
        df[col].fillna(df[col].mean(), inplace=True)

    scaler = StandardScaler()
    df_scaled = df.copy()
    df_scaled[numeric_cols] = scaler.fit_transform(df[numeric_cols])
    kmeans = KMeans(n_clusters=3, random_state=42)
    df_scaled['cluster'] = kmeans.fit_predict(df_scaled[numeric_cols])

    cluster_order = df_scaled.groupby('cluster')['calories'].mean().sort_values().index.tolist()
    cluster_label_map = {
        cluster_order[0]: 'Healthy',
        cluster_order[1]: 'Moderate',
        cluster_order[2]: 'High Calorie'
    }
    df_scaled['category'] = df_scaled['cluster'].map(cluster_label_map)

    messagebox.showinfo("Success", "Dataset uploaded and analyzed successfully!")
    output_box.insert(tk.END, f"File: {file_path}\nRows: {len(df)} | Columns: {len(df.columns)}\n")
    output_box.insert(tk.END, "Clusters: Healthy / Moderate / High Calorie\n\n")

def show_clusters():
    global df_scaled
    if df_scaled is None:
        messagebox.showwarning("Warning", "Please upload a dataset first.")
        return
    plt.figure(figsize=(8,6))
    for cat in df_scaled['category'].unique():
        subset = df_scaled[df_scaled['category'] == cat]
        plt.scatter(subset['fat'], subset['calories'], label=cat, alpha=0.6, edgecolors='k')
    plt.xlabel('Fat (standardized)')
    plt.ylabel('Calories (standardized)')
    plt.title('Nutrition Clusters (Fat vs Calories)')
    plt.legend()
    plt.show()

def analyze_food():
    global df, df_scaled
    if df_scaled is None:
        messagebox.showwarning("Warning", "Please upload a dataset first.")
        return

    food_name = food_entry.get().strip()
    if not food_name:
        messagebox.showwarning("Warning", "Enter a food name.")
        return

    matches = df_scaled[df_scaled['name'].str.lower() == food_name.lower()]
    if matches.empty:
        partial = df_scaled[df_scaled['name'].str.contains(food_name, case=False, na=False)]
        if partial.empty:
            output_box.insert(tk.END, f"'{food_name}' not found.\n")
            return
        matches = partial

    idx = matches.index[0]
    cal_raw = df.loc[df_scaled.index[idx], 'calories']
    category = df_scaled.loc[idx, 'category']

    output_box.insert(tk.END, f"\n {df.loc[df_scaled.index[idx], 'name']} → {cal_raw:.1f} cal | {category}\n")

    same_cluster = df_scaled[df_scaled['category'] == category].index
    candidates = df.loc[same_cluster].copy()
    candidates['calories'] = pd.to_numeric(candidates['calories'], errors='coerce')
    healthier = candidates[candidates['calories'] < cal_raw].sort_values('calories')

    if healthier.empty:
        output_box.insert(tk.END, "No healthier item in same cluster.\n\n")
    else:
        output_box.insert(tk.END, " Healthier alternatives:\n")
        for _, row in healthier.head(3).iterrows():
            output_box.insert(tk.END, f"  • {row['name']} ({row['calories']} cal)\n")
        output_box.insert(tk.END, "\n")

btn_frame = tk.Frame(root, bg="#e8f1f2")
btn_frame.pack(pady=15)

upload_btn = tk.Button(btn_frame, text=" Upload Dataset", bg="#4caf50", fg="white",
                       font=("Arial", 12, "bold"), width=18, command=upload_dataset)
upload_btn.grid(row=0, column=0, padx=10)

cluster_btn = tk.Button(btn_frame, text=" Show Clusters", bg="#2196f3", fg="white",
                        font=("Arial", 12, "bold"), width=18, command=show_clusters)
cluster_btn.grid(row=0, column=1, padx=10)

food_frame = tk.Frame(root, bg="#e8f1f2")
food_frame.pack(pady=5)
tk.Label(food_frame, text="Enter Food Name:", bg="#e8f1f2", font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=5)
food_entry = tk.Entry(food_frame, width=30, font=("Arial", 12))
food_entry.pack(side=tk.LEFT, padx=5)
analyze_btn = tk.Button(food_frame, text=" Analyze", bg="#ff9800", fg="white",
                        font=("Arial", 12, "bold"), width=12, command=analyze_food)
analyze_btn.pack(side=tk.LEFT, padx=5)

output_box = scrolledtext.ScrolledText(root, width=100, height=20, font=("Consolas", 10), bg="#ffffff", fg="#333")
output_box.pack(pady=15)

footer = tk.Label(root, text="Developed using Python, Tkinter & Machine Learning",
                  bg="#6bbf59", fg="white", font=("Arial", 10))
footer.pack(fill=tk.X)

root.mainloop()
