# Practical 28: Demonstrate Bias-Variance Tradeoff
# Compare decision-tree models with different maximum depths.

try:
    from sklearn.datasets import make_moons
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.metrics import accuracy_score
except ImportError:
    print("Install scikit-learn using: python -m pip install scikit-learn")
    raise SystemExit

X, y = make_moons(n_samples=300, noise=0.25, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42
)

for depth in [1, 2, 3, 5, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
    train_acc = accuracy_score(y_train, model.predict(X_train))
    test_acc = accuracy_score(y_test, model.predict(X_test))
    print(f"Max depth={depth}: training accuracy={train_acc:.2f}, "
          f"testing accuracy={test_acc:.2f}")
print("A very shallow tree may underfit; a very deep tree may overfit.")
