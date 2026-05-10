import io
import matplotlib.pyplot as plt

def create_score_graph(pre_score, post_score, student_name) -> bytes:
    # Clear any existing figure
    plt.clf()
    
    labels = ["Before (Pre-Quiz)", "After (Re-Quiz)"]
    scores = [pre_score, post_score]
    colors = ["red", "green"]

    # Create the bar chart
    bars = plt.bar(labels, scores, color=colors)

    # Set y-axis limit and label
    plt.ylim(0, 100)
    plt.ylabel("Score (%)")

    # Set title
    plt.title(f"{student_name} — Before vs After Score")

    # Add text on top of each bar
    for bar in bars:
        yval = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2, 
            yval + 2, 
            f"{yval}%", 
            ha='center', 
            va='bottom'
        )

    # Save to BytesIO buffer as PNG
    buf = io.BytesIO()
    plt.savefig(buf, format="png", bbox_inches='tight')
    plt.close()
    
    return buf.getvalue()
