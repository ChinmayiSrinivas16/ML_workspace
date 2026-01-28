from sklearn.linear_model import LinearRegression

x = [[1], [2], [3], [4], [5], [6]]
y = [30, 50, 70, 90, 110, 130]

model = LinearRegression()
model.fit(x, y)
print(model.predict([[6]]))
print(type(x))
