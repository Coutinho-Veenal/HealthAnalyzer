import matplotlib
matplotlib.use('Agg')  
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

def generate_graph(df, disease):
    plt.clf() 

    time = df['Time']
    values = df[disease]
   
    safe_limits = {
        'Cholesterol': 200,
        'BP': 120,
        'Diabetes': 100,
        'Anaemia': 12,
        'Thyroid': 4.5
    }

    graph_type = {
        'Cholesterol': 'bar',
        'BP': 'scatter_reg',
        'Diabetes': 'line',
        'Anaemia': 'histogram',
        'Thyroid': 'pie'
    }

    plt.figure(figsize=(10, 6))
    plot_kind = graph_type.get(disease, 'line')

    if plot_kind == 'line':
        plt.plot(time, values, marker='o', linestyle='-', color='blue')
        plt.xticks(rotation=45)

    elif plot_kind == 'scatter_reg':
        plt.scatter(time, values, color='blue', label='Data points')
        sns.regplot(x=np.arange(len(values)), y=values.to_numpy(), scatter=False, color='red', label='Trend line')
        plt.xticks(ticks=np.arange(len(time)), labels=time, rotation=45, ha='right')
        plt.legend()

    elif plot_kind == 'bar':
        sns.barplot(x=time, y=values, palette='Blues')
        plt.xticks(rotation=45, ha='right')

    elif plot_kind == 'histogram':
        plt.hist(values, bins=5, color='orange', edgecolor='black')
        plt.xlabel('Anaemia Value')
        plt.ylabel('Frequency')
        plt.title('Anaemia Value Distribution')

    elif plot_kind == 'pie':
        
        labels = [str(t) for t in time]
        plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=90, colors=sns.color_palette("pastel"))
        plt.title('Thyroid Proportion Over Time')
        plt.axis('equal') 

    else:
        plt.plot(time, values, marker='o')
        plt.xticks(rotation=45, ha='right')

   
    if plot_kind not in ['histogram', 'pie']:
        safe = safe_limits.get(disease, None)
        if safe is not None:
            plt.axhline(y=safe, color='red', linestyle='--', label='Safe Limit')
            plt.legend()

    
    if plot_kind not in ['histogram', 'pie']:
        plt.xlabel('Time')
        plt.ylabel(disease)
        plt.title(f"{disease} Over Time")

    plt.tight_layout()

    
    os.makedirs('static', exist_ok=True)

    filename = f'static/{disease}_graph.png'
    plt.savefig(filename)
    plt.close()

    return filename
