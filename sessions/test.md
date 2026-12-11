### 1. Question

A packer has 47 items and fills boxes of 6 items each.

**Which expression gives the number of items left over after as many full boxes as possible are filled?**

### Options

- [ ] `47 // 6`
- [x] **`47 % 6`** _(Correct Answer)_
- [ ] `47 / 6`
- [ ] `47 ** 6`

### Answer Explanation

The modulus operator `%` returns the remainder of a division, so `47 % 6` is `5`, the items left after `7` full boxes. `47 // 6` gives the number of full boxes (`7`), `47 / 6` gives the decimal quotient `7.83...`, and `47 ** 6` is exponentiation, which has nothing to do with packing.

---

### 2. Question

A batch job calls an LLM API for many items and wraps each call in retry logic.

**Which behaviours of the retry wrapper are appropriate?**

### Options

- [ ] Retrying a 401 response after the same short wait before every attempt
- [x] **Raising an error for an item once the maximum number of attempts has been exceeded** _(Correct Answer)_
- [x] **Waiting longer before each successive retry, for example 2, 4 and then 8 seconds** _(Correct Answer)_
- [ ] Repeating a request that returned status 200 until the attempt limit is reached

### Answer Explanation

Retry logic with exponential backoff retries up to a maximum number of attempts with an increasing wait (2, 4, 8 seconds), stops as soon as a 200 response arrives, and raises an error when the maximum is exceeded. Repeating a successful 200 response wastes calls. A 401 means the authorization header is missing or invalid, so waiting and retrying cannot fix it, and it should be corrected rather than retried.

---

### 3. Question

A hospital has records with several hundred variables and complex interactions between them. One team wants the strongest possible readmission predictions and does not need to see which variables drive each prediction. A second team must keep a small set of variables chosen by clinicians and be able to add or remove any variable on request.

**Which pairing of models fits the two teams?**

### Options

- [ ] Logistic regression for the first team, and Random Forest for the second team
- [x] **Random Forest for the first team, and logistic regression for the second team** _(Correct Answer)_
- [ ] A single decision tree for the first team, and Random Forest for the second team
- [ ] Random Forest for the first team, and a single decision tree for the second team

### Answer Explanation

A Random Forest excels on large datasets with hundreds of variables and complex interactions, and it performs automatic variable selection through ensemble voting, which suits the team that does not need to see which variables drive each prediction. When tight control over the variables is needed, logistic regression is the better choice because the analyst decides exactly which variables enter the model. The reverse pairing puts a forest where variable control is required and a simple model where the data are high-dimensional and interacting. A single decision tree is prone to overfitting on such data and chooses its own variables, so it does not give clinicians control either.

---

### 4. Question

A `delivery_days` column in a retail table has a mean of 6.2, a median of 4, a minimum of 1 and a maximum of 45.

**Select every correct statement.**

### Options

- [x] **The column is right-skewed, with most values on the left and a tail stretching toward higher values.** _(Correct Answer)_
- [ ] A mean that sits above the median indicates that the column contains no outliers at the high end.
- [x] **A box plot of the column would display its median, its quartile ranges and the high-end outliers.** _(Correct Answer)_
- [ ] The column is left-skewed, with most values on the right and a tail stretching toward lower values.

### Answer Explanation

A mean well above the median, together with a long tail toward the maximum of 45, is the pattern of a right-skewed distribution: most values are concentrated on the left and a tail of high-end outliers pulls the mean upward. A box plot displays the median, the quartile ranges and the outliers, so the high values would show up there. Left skew has the opposite pattern, with a tail toward low values and a mean below the median. A mean above the median is a sign of high-end outliers, not an indication that there are none.

---

### 5. Question

`customers(customer_id, name)` holds Rohan (1) and Meera (2). `orders(order_id, customer_id)` holds (101, 1), (102, 1) and (103, 9). A report must list every order, showing NULL as the customer name when no customer matches, and must not list customers who have no orders.

**Which join type completes `FROM customers c ___ orders o ON c.customer_id = o.customer_id`?**

### Options

- [ ] FULL JOIN
- [ ] LEFT JOIN
- [ ] INNER JOIN
- [x] **RIGHT JOIN** _(Correct Answer)_

### Answer Explanation

A RIGHT JOIN keeps every row of the right-hand table, here orders, and attaches the matching customer when there is one, so order 103 appears with a NULL name while Meera, who has no orders, is left out. A LEFT JOIN would keep Meera but drop order 103, an INNER JOIN would drop order 103 as well, and a FULL JOIN would keep order 103 and also list Meera with NULL order columns, which the report must not do.

---

### 6. Question

Four-fold cross-validation is run on a 1,200-row table, with nothing held back as a separate test set.

**Which statement about the four rounds is correct?**

### Options

- [ ] Each round trains on 900 rows and validates on 300; every row is validated in all four rounds and trained on in none.
- [ ] Each round trains on 300 rows and validates on 900; every row is validated exactly once and trained on in three rounds.
- [x] **Each round trains on 900 rows and validates on 300; every row is validated exactly once and is trained on in three of the four rounds.** _(Correct Answer)_
- [ ] Each round trains on 900 rows and validates on 300; every row is validated once and trained on in all four rounds.

### Answer Explanation

Four folds split the 1,200 rows into four blocks of 300. In each round one block is the validation set and the other three blocks, 900 rows, form the training set. A given row sits in the validation block in exactly one round and in the training blocks in the other three, so every row is validated exactly once and trained on several times, and no data is wasted. Training on 300 rows reverses the roles of the blocks, and a row cannot be validated in every round or trained on in every round, because it is held out in the round where its own block is the validation set.

---

### 7. Question

A data scientist summarises how a Random Forest produces a prediction.

**Select every point that holds true.**

### Options

- [ ] Every tree considers all available variables at every split to keep the trees diverse
- [ ] A predicted probability of 0.997 means the class is certain to be correct
- [x] **`max_features` controls how many variables are sampled at each split decision** _(Correct Answer)_
- [x] **The final prediction is the majority vote across the predictions of the individual trees** _(Correct Answer)_

### Answer Explanation

Each tree in a forest predicts independently, and the final output is the majority vote of those predictions. `max_features` is the hyperparameter that sets how many randomly chosen variables are considered at each split, which makes different trees use different splitting variables. Letting every tree see every variable at every split removes that source of diversity, so trees would tend to pick the same dominant variable. Even a probability as high as 0.997 is a probability: predictions are never 100% certain and always carry some chance of error.

---

### 8. Question

A team is picking between zero-shot, few-shot and chain-of-thought prompts and notes down several points.

**Which notes are correct? (Select all that apply.)**

### Options

- [x] **Few-shot examples should represent all the categories equally** _(Correct Answer)_
- [x] **Zero-shot prompting can give inconsistent results on specific categorization tasks** _(Correct Answer)_
- [x] **Chain-of-thought prompting produces longer outputs and increases token costs** _(Correct Answer)_
- [ ] Few-shot prompting works best when 50 or more examples are supplied

### Answer Explanation

Few-shot examples work best when they cover every category equally, otherwise the pattern the model learns is lopsided. Chain-of-thought asks for step-by-step reasoning, which lengthens outputs, uses more tokens and raises API costs, so it should be reserved for complex reasoning. Zero-shot prompting gives instructions without examples and can be inconsistent and less reliable for specific categorization. Typical few-shot prompts use between 1 and 10 examples, with 5 usually optimal, so a requirement of 50 or more is not accurate.

---

### 9. Question

While reducing overfitting in a single decision tree, an analyst writes down several ideas about growth limits.

**Pick all of the ideas that are accurate.**

### Options

- [x] **`min_samples_leaf` sets the minimum number of observations a leaf node must hold** _(Correct Answer)_
- [x] **Depth is measured from the root node to the furthest leaf node, and `max_depth` caps that distance** _(Correct Answer)_
- [x] **Lowering `max_depth` can remove some necessary splits yet still protects against overfitting** _(Correct Answer)_
- [ ] Choosing which branches to prune in an overgrown tree is straightforward and obvious

### Answer Explanation

Tree depth counts levels from the root to the furthest leaf, and `max_depth` restricts that growth. `min_samples_leaf` is the minimum number of observations required at a leaf node and also limits tree growth. Reducing `max_depth` may eliminate some necessary splits, but the aim is a balance between training and test performance rather than maximum training accuracy. Pruning removes unnecessary branches after the fact, but deciding which branches to prune is difficult, which is why preventing the tree from growing too deep is the better approach.

---

### 10. Question

A reviewer audits notes on reading files, locating paths and calling web endpoints.

**Choose every note that is accurate.**

### Options

- [x] **A response status code of 200 means that a GET request succeeded** _(Correct Answer)_
- [ ] `f.read()` returns a list that holds one string per line of the file
- [x] **`Path.mkdir(exist_ok=True)` does not fail when the directory already exists** _(Correct Answer)_
- [x] **`Path.exists()` reports whether a file or directory is present at a path** _(Correct Answer)_

### Answer Explanation

`Path.exists()` checks for a file or directory, a status code of 200 signals a successful GET request, and `mkdir` with `exist_ok=True` tolerates a directory that is already there. `f.read()` returns the whole content as a single string, while `f.readlines()` is the method that returns a list of lines.

---

### 11. Question

A retail site's prompt, "What do you think of this review?", returns long free-form paragraphs. The site needs exactly one of three labels, positive, negative or neutral, and nothing else.

**Which rewritten prompt best meets that need?**

### Options

- [x] **"You are a sentiment analysis assistant for a retail site. Classify the review as positive, negative or neutral. Respond with only the label. Do not create new labels."** _(Correct Answer)_
- [ ] "You are a friendly assistant for a retail site. Tell me what you think of the review and explain your reasoning in as much detail as you can."
- [ ] "Classify the review for a retail site. You may introduce any new labels that describe it better. Respond with only the label for the review."
- [ ] "You are a sentiment analysis assistant for a retail site. Classify the review as positive, negative or neutral, and explain your reasoning step by step."

### Answer Explanation

An effective prompt defines the role, states the task, fixes the output format and lists constraints, so assigning a sentiment-analysis role, naming the three labels, asking for only the label and forbidding new labels removes every source of free-form output. A friendly, open request with a request for detailed reasoning keeps the long paragraphs. Allowing new labels breaks the three-label requirement, and creating new categories when told not to is a common mistake. Asking for step-by-step reasoning adds exactly the extra text the site does not want and wastes tokens on a simple classification.

---

### 12. Question

An engineering lead summarises the hallucination problem and its remedy for new team members.

**Which statements are correct?**

### Options

- [ ] A grounded LLM treats its training knowledge as a backup source, so it fills any gap that the context leaves
- [x] **An ungrounded LLM fabricates answers when it lacks reliable information, so its replies can sound confident yet be wrong** _(Correct Answer)_
- [x] **Grounding restricts the LLM to the supplied context, so an answer missing from that context should be declined** _(Correct Answer)_
- [x] **Retraining an LLM on every new set of documents is cost-prohibitive, so documents are supplied as context at query time** _(Correct Answer)_

### Answer Explanation

LLMs tend to fabricate confident but incorrect answers when they lack reliable information, retraining on new documents is cost-prohibitive, and grounding constrains responses to the provided context, so when the context lacks the answer the LLM should say it does not have enough information. Using training knowledge as a backup for gaps would defeat the purpose of grounding.

---

### 13. Question

A Random Forest trained on 30 variables was saved to a file earlier and is now restored in a new session.

```python
# loaded_model is the restored Random Forest
new_patient = np.array([...30 values...])   # shape (30,)
loaded_model.predict(new_patient)           # fails
```

**Which change lets the loaded model return a prediction for this one patient without retraining?**

### Options

- [x] **Reshape the 30 values into a single row of 30 columns and pass that array to `predict`** _(Correct Answer)_
- [ ] Reshape the 30 values into 30 rows of a single column and pass that array to `predict`
- [ ] Call `loaded_model.fit` on the 30 values first, and then call `predict` on the same array
- [ ] Save the model to its file again before calling `predict` on the same 1-D array

### Answer Explanation

A loaded model expects the data in the same layout it was trained on: rows are observations and columns are the 30 variables. One patient is therefore one row of 30 columns, which is what reshaping the values to appropriate dimensions produces. Thirty rows of one column would present 30 observations with a single variable each, which does not match the 30 variables the model was trained on. Calling `fit` on a single patient would retrain the model, which is what loading was meant to avoid, and no target is available anyway. Saving the model to its file again changes nothing about the shape of the input array.

---

### 14. Question

A team trains a Random Forest on one computer and wants a colleague to make predictions for new patients on another computer without retraining.

**Which approach achieves this?**

### Options

- [ ] Save the feature importance values and rebuild the forest from them on the other computer
- [ ] Save the training data only, and rerun `fit` on the other computer before each new prediction
- [x] **Save the trained model with `joblib.dump` and load it with `joblib.load` on the other computer** _(Correct Answer)_
- [ ] Save the test set predictions and look up each new patient's label in that saved file

### Answer Explanation

Pickling converts the trained model into a serialized file with `joblib.dump`, and `joblib.load` restores it so that it can be moved between computers and used for predictions without retraining. Saving only the data forces the whole model to be fitted again, which is exactly what the colleague wants to avoid. Feature importance values summarise which variables matter but do not contain the trees, so the forest cannot be rebuilt from them. Predictions on a test set apply only to those test rows and cannot supply labels for new patients.

---

### 15. Question

A pipeline is defined with `StandardScaler` as step 1 and `LogisticRegression` as step 2, and `pipeline.fit(X_train, y_train)` is called.

**What happens?**

### Options

- [x] **`X_train` is scaled first, and the scaled values are then used to fit the logistic regression** _(Correct Answer)_
- [ ] The logistic regression is fitted first, and its coefficients are then scaled by the `StandardScaler`
- [ ] The scaler and the model are fitted on separate copies of `X_train`, and their outputs are averaged
- [ ] Only the final step is fitted, and the scaling must be run separately by the user afterwards

### Answer Explanation

A pipeline combines its steps into a single workflow in a fixed order, so one `fit` command runs scaling first and then trains the model on the scaled data. This is what guarantees consistent preprocessing order. Fitting the model before scaling reverses the order. A pipeline does not average the outputs of its steps, because each step feeds the next. It also does not leave earlier steps to the user, since removing that manual work is the point of using a pipeline.

---

### 16. Question

A regression model predicts the values 5, 5, 8 and 13 for four test rows whose actual values are 3, 5, 9 and 11. Using R² = 1 - (SSR / SST), where SSR is the sum of the squared residuals and SST is the sum of the squared deviations of the actual values from their mean, compute R².

**Enter the answer rounded to 3 decimal places.**

### Options

- **Correct Answer:** `0.775` _(Accepted range: 0.774 to 0.776)_

### Answer Explanation

The mean of the actual values is (3 + 5 + 9 + 11) / 4 = 7, so SST = (3-7)² + (5-7)² + (9-7)² + (11-7)² = 16 + 4 + 4 + 16 = 40. The residuals, predicted minus actual, are 2, 0, -1 and 2, so SSR = 4 + 0 + 1 + 4 = 9. R² = 1 - 9 / 40 = 1 - 0.225 = 0.775, which stays 0.775 at 3 decimal places.

---

### 17. Question

A script runs `resp = requests.get(url, timeout=5)` and the response status code is 200.

**Which option gives the response body as ready-to-use Python data?**

### Options

- [ ] Use `json.dumps(resp.text)` to get the body as Python lists and dictionaries
- [ ] Use `resp.text` to get the body as Python lists and dictionaries
- [ ] Use `resp.status_code` to get the body as Python lists and dictionaries
- [x] **Use `resp.json()` to get the body as Python lists and dictionaries** _(Correct Answer)_

### Answer Explanation

The `.json()` method of the response parses the body into Python lists and dictionaries. The `.text` attribute returns the raw body as a plain string, `.status_code` is only the number 200 that signals success, and `json.dumps` works in the opposite direction by turning Python data into a JSON string, so applying it to the text does not produce usable data.

---

### 18. Question

In an Orders sheet, status is in `F2:F11`, order amount is in `E2:E11` and customer segment is in `H2:H11`. A dashboard cell must show how many orders are both Completed and from the Enterprise segment.

**Which formula does this?**

### Options

- [ ] `=COUNTIF(F2:F11, "Completed", H2:H11, "Enterprise")`
- [x] **`=COUNTIFS(F2:F11, "Completed", H2:H11, "Enterprise")`** _(Correct Answer)_
- [ ] `=COUNTIF(F2:F11, "Completed") + COUNTIF(H2:H11, "Enterprise")`
- [ ] `=SUMIFS(E2:E11, F2:F11, "Completed", H2:H11, "Enterprise")`

### Answer Explanation

`COUNTIFS` counts the rows that satisfy every range and criteria pair, so pairing Status with "Completed" and Segment with "Enterprise" counts only orders that meet both. `COUNTIF` accepts a single range and criteria, so passing a second pair to it is not a valid use. Adding two separate `COUNTIF` results counts completed orders and Enterprise orders independently, double-counting orders that satisfy both and including ones that satisfy only one. `SUMIFS` adds up amounts instead of counting orders.

---

### 19. Question

```python
for subject, group in df.groupby('subject'):
    plt.scatter(group['hours'], group['score'])
```

Each subject appears in its own colour, but the chart has no way to tell the subjects apart.

**Which change adds a legend entry for every subject?**

### Options

- [x] **Pass `label=subject` to `plt.scatter` inside the loop, then call `plt.legend()` once after the loop** _(Correct Answer)_
- [ ] Pass `label=group` to `plt.scatter` inside the loop, then call `plt.legend()` once after the loop
- [ ] Pass `color=subject` to `plt.scatter` inside the loop, then call `plt.legend()` once after the loop
- [ ] Pass `label=subject` to `plt.scatter` inside the loop, then call `plt.title()` once after the loop

### Answer Explanation

Each group needs a label so that the legend has a name to show, which is done by passing `label=subject` to the scatter call in the loop, and `plt.legend()` then draws the box once after all groups are plotted. The `group` variable is a whole DataFrame rather than a name, `color` sets the marker colour rather than naming the series, and `plt.title()` only adds a heading without creating legend entries.

---

### 20. Question

A list is created with `prices = [120, 450, 89, 310, 275]`, so it holds 5 elements.

**What happens when `print(prices[5])` runs?**

### Options

- [ ] The last element, 275, is printed on the screen
- [x] **An `IndexError` is raised and nothing gets printed** _(Correct Answer)_
- [ ] The first element, 120, is printed on the screen
- [ ] The default value 0 is printed on the screen

### Answer Explanation

Indexing is zero-based, so a list of 5 elements has positions 0 to 4, and position 5 is out of range, which raises an `IndexError`. Python does not fall back to the last element, wrap around to the first element, or supply a default value for a missing position.

---

### 21. Question

A customer-segmentation script is shown below.

```python
X = customers[['customer_id', 'annual_spend', 'purchase_frequency',
               'avg_basket_value', 'loyalty_years']]
scalar = StandardScaler()
X_scaled = scalar.fit_transform(X)
km = KMeans(n_clusters=3, n_init=10, random_state=42).fit(X_scaled)
```

**Which single change addresses the main flaw in the preprocessing?**

### Options

- [ ] Fit `StandardScaler` after the K-Means model rather than before the model
- [ ] Set `n_init` to 1 in KMeans before the model is fitted on the scaled data
- [x] **Drop the `customer_id` column from `X` before the scaling step is applied** _(Correct Answer)_
- [ ] Remove `random_state` from KMeans before the model is fitted on the scaled data

### Answer Explanation

Customer ID carries no information about customer behaviour, and non-predictive variables must be removed before scaling and clustering. Left in, it is standardised to the same scale as the real features and so contributes to every distance, distorting the clusters. `n_init` is the number of times K-Means is run with different initializations, keeping the best result, so lowering it to 1 weakens the fit rather than fixing preprocessing. Scaling must come before K-Means because the algorithm is sensitive to variable scales. `random_state` only controls reproducibility and does not affect the quality of the clusters.

---

### 22. Question

A RAG prompt template is written as follows.

```rust
Answer the question using only the context below.
If the answer is not contained in the context, say 'I don't have enough information.'
Context: {context}
Question: {question}
```

**Which statements about this template are correct?**

### Options

- [x] **The second line fixes the reply that the LLM gives when the context lacks the answer** _(Correct Answer)_
- [ ] `{question}` is replaced by the retrieved document chunks, and `{context}` is replaced by the user's query
- [x] **`{context}` is replaced by the retrieved document chunks before the prompt is sent to the LLM** _(Correct Answer)_
- [ ] The first line allows the LLM to fill missing facts from its training data when the context is incomplete

### Answer Explanation

The template has placeholders for the context and the question: the retrieved documents are injected in place of the context placeholder, and the user query fills the question placeholder, so swapping them is wrong. The second line defines the fallback reply 'I don't have enough information' for cases where the answer is not in the context. The first line instructs the LLM to use only the context, so it does not allow filling gaps from training data.

---

### 23. Question

```python
attempts = [4321, 1111, 2580, 9999]
tries = 3
i = 0
while tries > 0:
    if attempts[i] == 2580:
        print("Granted", i)
        break
    tries -= 1
    i += 1
print(tries)
```

**What does this program print? The two printed lines are written below as one line separated by the word then.**

### Options

- [ ] Granted 3, then 0
- [ ] Granted 2, then 2
- [x] **Granted 2, then 1** _(Correct Answer)_
- [ ] Granted 2, then 0

### Answer Explanation

The counter `tries` starts at 3 and `i` at 0. The entries at positions 0 and 1 do not match 2580, so each pass decrements `tries` and increments `i`, leaving `tries` at 1 and `i` at 2. At position 2 the match prints Granted 2 and `break` leaves the loop before the decrement runs, so the last line prints 1.

---

### 24. Question

```python
a = input("First: ")
b = input("Second: ")
print(a + b, int(a) + int(b), float(a) / int(b), type(a))
```

The user types 12 for the first prompt and 3 for the second.

**What is printed?**

### Options

- [ ] 123 15 4 `<class 'str'>`
- [ ] 15 15 4.0 `<class 'str'>`
- [x] **123 15 4.0 `<class 'str'>`** _(Correct Answer)_
- [ ] 123 15 4.0 `<class 'int'>`

### Answer Explanation

`input` always returns a string, so `a + b` joins the text 12 and 3 into 123, and `type(a)` reports `str`. `int(a) + int(b)` adds the numbers to give 15, and the `/` operator always produces a float, so `12.0 / 3` is `4.0`. The other outputs treat the inputs as numbers before conversion, drop the float result of division, or report the wrong type.

---

### 25. Question

A team is preparing a churn model and is deciding how to split and evaluate the data.

**Select every correct statement.**

### Options

- [ ] Cross-validation uses one fixed 80/20 split and repeats the evaluation on that same split several times.
- [x] **A 5-fold cross-validation score is generally a more robust estimate of performance than a score from a single split.** _(Correct Answer)_
- [x] **Using the same `random_state` value on the same data gives the same train-test split on every run.** _(Correct Answer)_
- [x] **Stratification matters most for imbalanced data, where a plain random split can starve the test set of one class.** _(Correct Answer)_

### Answer Explanation

A fixed `random_state` makes the random split reproducible, whereas without it the split differs on every run. Stratification keeps the class ratio the same in the training and test sets, which matters most for imbalanced data because a random split could otherwise leave the test set with almost none of the minority class and make the metrics meaningless. Cross-validation evaluates the model on several different folds and averages the results, so its score is generally a more robust estimate than the score from one split. Cross-validation does not reuse one fixed split; it uses a different split in each round and averages the results.

---

### 26. Question

A script sends an HTTP POST request to `https://openrouter.ai/api/v1/chat/completions`.

**Which statements about assembling this request are correct?**

### Options

- [x] **The `max_tokens` limit on the output length is set in the payload** _(Correct Answer)_
- [ ] The `Content-Type` header declares the payload to be plain text instead of JSON
- [x] **The `Authorization` header carries the value `Bearer` followed by the API key** _(Correct Answer)_
- [x] **The payload contains the model name and the `messages` array** _(Correct Answer)_

### Answer Explanation

The request has a URL, headers and a payload: the headers carry the `Authorization` value (`Bearer` followed by the key) and the content type, while the payload holds the model, the messages and parameters such as `temperature` and `max_tokens`. The `Content-Type` header is `application/json`, which declares a JSON payload, not plain text.

---

### 27. Question

While exploring a DataFrame `df` that has the default index 0, 1, 2, and so on, an analyst writes down several facts about selection and summaries.

**Which facts are accurate? Choose all that apply.**

### Options

- [ ] `df['salary']` returns a DataFrame, while `df[['salary']]` returns a one-dimensional Series
- [x] **`df.describe()` reports count, mean, standard deviation, minimum, quartiles and maximum** _(Correct Answer)_
- [x] **`df[df['city'].isin(['Pune', 'Delhi'])]` keeps rows whose city is Pune or Delhi** _(Correct Answer)_
- [ ] `df.loc[0:3, 'salary']` returns exactly three values from the salary column of `df`

### Answer Explanation

`describe()` summarises numeric columns with count, mean, standard deviation, minimum, quartiles and maximum, and `isin()` keeps the rows whose value matches any item in the list. `loc` includes both end labels, so `0:3` returns four values, and a single bracket returns a Series while the double bracket returns a DataFrame, the reverse of the statement.

---

### 28. Question

A chat client talks to a stateless LLM API, so every request must carry the system message and the complete conversation so far. The conversation has 4 user turns, and the assistant answers each turn before the next one is sent, with every reply appended to the history. Request 1 contains the system message and user turn 1, and each later request ends with the newest user message.

**Counting every message object each time it is transmitted, how many message objects are sent across the four requests in total?**

### Options

- **Correct Answer:** `20`

### Answer Explanation

Because each call is independent, request `k` carries the system message, the `k - 1` earlier user messages with their `k - 1` assistant replies, and the newest user message, which is `2k` message objects. The four requests therefore carry 2, 4, 6 and 8 message objects, and `2 + 4 + 6 + 8` equals `20`.

---

### 29. Question

**Which call creates exactly 5 equally spaced numbers from 0 up to and including 10?**

### Options

- [ ] `np.arange(0, 10, 5)`
- [x] **`np.linspace(0, 10, 5)`** _(Correct Answer)_
- [ ] `np.arange(0, 10, 2)`
- [ ] `np.linspace(0, 5, 10)`

### Answer Explanation

`np.linspace(start, stop, num)` returns `num` equally spaced values including both ends, so `np.linspace(0, 10, 5)` gives `0, 2.5, 5, 7.5` and `10`. `np.arange(0, 10, 5)` gives only `0` and `5`, `np.arange(0, 10, 2)` gives `0, 2, 4, 6` and `8` because the stop value is excluded, and `np.linspace(0, 5, 10)` produces 10 values between 0 and 5.

---

### 30. Question

A dataset is 85% benign and 15% malignant. The code below is run several times, and both the share of malignant cases in the test set and the fitted forest change from run to run.

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)
```

**Which edit makes both splits keep the class ratio and makes the split and the forest's bags and variable selections identical on every run?**

### Options

- [ ] Pass `random_state=42` to both `train_test_split` and `RandomForestClassifier`, and do not set `stratify` at all
- [ ] Pass `stratify=y` to `train_test_split`, and pass `random_state=42` to `RandomForestClassifier` only, not to `train_test_split`
- [x] **Pass `stratify=y` to `train_test_split`, and pass `random_state=42` to both `train_test_split` and `RandomForestClassifier`** _(Correct Answer)_
- [ ] Pass `stratify=y` to `train_test_split`, and pass `random_state=42` to `train_test_split` only, not to the forest

### Answer Explanation

`stratify=y` maintains the class distribution in both the training and test sets, so the 85/15 ratio is preserved instead of drifting from run to run. `random_state` fixes the random sampling: in `train_test_split` it fixes which rows land in each part, and in `RandomForestClassifier` it fixes the bags of observations and the variable selections at each split. Seeding the forest only leaves the split different every run, so the forest is trained on different data each time. Seeding both without stratification makes runs repeatable but gives no guarantee that the class ratio is kept in both parts. Seeding the split only leaves the forest's own sampling unseeded, so the trees differ between runs.

---

### 31. Question

A charting guide lists several rules of thumb for Matplotlib.

**Choose every rule that is accurate.**

### Options

- [x] **`plt.scatter()` suits examining the relationship between two continuous variables** _(Correct Answer)_
- [ ] A line plot is the best choice for comparing totals across unordered categories
- [x] **`np.random.seed()` makes randomly generated plot data reproducible between runs** _(Correct Answer)_
- [ ] `plt.tight_layout()` rescales the y-axis to start at zero on every chart

### Answer Explanation

A scatter plot shows the relationship between two continuous variables, and fixing the random state with `np.random.seed()` makes generated data identical on every run. Bar charts rather than line plots suit comparisons across categories, and `tight_layout` adjusts spacing to prevent label cutoff and has no effect on the y-axis baseline.

---

### 32. Question

A fitted loan-approval logistic regression returns `predict_proba = [0.35, 0.65]` for one applicant, and `model.score(X_test, y_test)` returns `0.88` on the test set.

**Select every correct statement.**

### Options

- [ ] The probability of class 0 for this applicant is 0.65, and the probability of class 1 is 0.35 for the same row.
- [ ] The two probabilities add up to 1 only when the cutoff is left at its default value of 0.5, and not otherwise.
- [x] **Under the default cutoff of 0.5, the applicant is predicted as class 1 (approved) by the model.** _(Correct Answer)_
- [x] **The accuracy of the model on the test set is 88%, meaning 88 of every 100 test rows are classified correctly.** _(Correct Answer)_

### Answer Explanation

The second column of `predict_proba` is the probability of class 1, so the applicant has a class-1 probability of 0.65, which is above the default cutoff of 0.5 and gives a prediction of class 1. The `score` method returns accuracy on a 0 to 1 scale, so 0.88 means 88% of the test rows are classified correctly. The first column, 0.35, is the probability of class 0, not 0.65. The two class probabilities always add up to 1 whatever cutoff is used, because the cutoff only decides how the probability is turned into a label.

---

### 33. Question

Two regression models are trained on the same table. Model 1 is an ordinary linear regression on highly correlated features, with a train R² of 0.97 and a test R² of 0.41. Model 2 has a train R² of 0.38 and a test R² of 0.36.

**Which reading is correct?**

### Options

- [x] **Model 1 overfits and Ridge regularization would stabilize it; Model 2 underfits.** _(Correct Answer)_
- [ ] Model 1 underfits and Ridge regularization would stabilize it; Model 2 overfits.
- [ ] Model 1 overfits and Ridge regularization would not help it; Model 2 underfits.
- [ ] Model 1 overfits and Ridge regularization would stabilize it; Model 2 overfits.

### Answer Explanation

Model 1 scores very well on the training data and poorly on the test data, which is the signature of overfitting, and with highly correlated features regularization such as Ridge shrinks the unstable coefficients and improves stability. Model 2 scores poorly on both the training and the test data, with R² values below 0.5, which is the signature of underfitting: the model is too simple to capture the pattern. Calling Model 1 underfit reverses the diagnosis, saying Ridge would not help ignores the multi-collinearity it is meant to address, and calling Model 2 overfit ignores that its training score is also poor.

---

### 34. Question

A developer sets the temperature to exactly 0 when calling a large language model.

**Under the standard convention, what does this setting do to next-token selection?**

### Options

- [ ] The model samples the next token according to the natural probability distribution
- [x] **The model always selects the highest-probability next token from the vocabulary** _(Correct Answer)_
- [ ] The model flattens the probability distribution across all the candidate tokens
- [ ] The model keeps only the top tokens up to a cumulative probability threshold

### Answer Explanation

At temperature 0 the model always picks the highest-probability token, which makes the output highly deterministic. A temperature of 1 is the setting that uses the natural probability distribution, and values above 1 flatten the distribution so that options become more equally likely and the output more random and creative. Limiting the vocabulary to the tokens whose probabilities reach a cumulative threshold is the Top-P mechanism, which is a separate control from temperature.

---

### 35. Question

An analyst builds a pivot table on an Orders sheet with the fields Region, Segment, Status and Amount.

**Select every correct statement.**

### Options

- [ ] Each cell of the pivot table needs its own formula for the totals to stay correct when the source data changes.
- [ ] Placing Segment in Rows puts the Segment values across the top of the table as column headers.
- [x] **Placing Amount in Values aggregates it, and a sum is the usual choice for an amount field.** _(Correct Answer)_
- [x] **Placing Status in Filters limits the whole pivot table to the chosen status without adding a row or column header.** _(Correct Answer)_

### Answer Explanation

In a pivot table, a numeric field placed in Values is aggregated, with a sum being the typical choice for an amount, and a field placed in Filters restricts the entire table, so Status can be set to Completed without appearing as a row or column header. A pivot table builds its summary without formulas and updates automatically when the source data changes, so it does not need a formula in each cell. Row headers come from fields placed in Rows and column headers come from fields placed in Columns, so Segment in Rows would give one row per segment, not a set of columns.

---

### 36. Question

A search is run and two numbers are printed.

```python
grid = GridSearchCV(estimator=RandomForestClassifier(random_state=42),
                    param_grid=param_grid, cv=5, scoring='accuracy', n_jobs=-1)
grid.fit(X_train, y_train)
print(grid.best_score_)                              # 0.86
print(grid.best_estimator_.score(X_test, y_test))    # 0.79
```

**Which reading of the two numbers is correct?**

### Options

- [ ] `0.86` is the training accuracy of the best model, and `0.79` is the mean cross-validation score of that model
- [ ] `0.86` is the score on the held-out test data, and `0.79` is the mean cross-validation score on the training data
- [x] **`0.86` is the mean cross-validation score on the training data, and `0.79` is the score on the held-out test data** _(Correct Answer)_
- [ ] `0.86` and `0.79` are the best and the worst fold scores obtained within the same cross-validation run

### Answer Explanation

`best_score_` reports the mean validation score of the best combination across the cross-validation folds, all of which are cut from `X_train`. `best_estimator_` is the model to use for predictions on test data, so scoring it on `X_test` gives the performance on data the search never touched. The two numbers therefore come from different data and are compared to judge consistency between validation and test performance. The reverse assignment misplaces the test score, and a training accuracy is not what `best_score_` returns. The best and worst fold scores of one run are not reported by these two lines.

---

### 37. Question

```python
lines = ["red", "green", "blue"]
with open("colors.txt", "w") as f:
    f.writelines(lines)
    f.write("\n")
with open("colors.txt", "a") as f:
    f.writelines(["teal\n", "pink"])
with open("colors.txt") as f:
    data = f.readlines()
print(len(data))
```

**What is printed?**

### Options

- [ ] 4
- [ ] 5
- [x] **3** _(Correct Answer)_
- [ ] 2

### Answer Explanation

`writelines` adds no separators, so `red`, `green` and `blue` are joined into one line, and the following write of a newline ends that line. The append step adds `teal` with its newline as a second line and `pink` with no newline as a third line, so `readlines` returns three items: the joined colours, `teal` and `pink`. Counting each list item as its own line gives 5, and the other values come from miscounting the appended text.

---

### 38. Question

A startup is building an agent that must try models from OpenAI, Anthropic and Google, compare their pricing, and switch to another provider when one is unavailable, without rewriting the integration code for each vendor.

**Which access choice fits best?**

### Options

- [x] **A unified gateway such as Open Router, which exposes many providers' models through one API key and endpoint** _(Correct Answer)_
- [ ] Each provider's own SDK, which supplies one shared set of credentials covering every vendor's models
- [ ] One proprietary model from a single provider, which removes the need to compare pricing or handle outages
- [ ] The ChatGPT web interface, which allows automated workflows and integration with custom tools or agents built by the team

### Answer Explanation

Open Router is a unified gateway to models from multiple providers through one API key and endpoint structure, which allows comparing prices, falling back when a provider is unavailable and keeping the same code whichever model is chosen. Direct provider SDKs need separate credentials for each provider. A single proprietary model removes none of the pricing or reliability concerns, and chat interfaces do not allow automation or integration with custom tools.

---

### 39. Question

Standard scaling, `(Xi - μ) / σ`, is applied to two variables. For `annual_spend`, μ = 60,000 INR and σ = 15,000 INR, and customer P spends 90,000 INR. For `monthly_visits`, μ = 6 and σ = 2, and customer Q makes 11 visits.

**Which comparison of the scaled values is correct?**

### Options

- [ ] Customer P has the higher scaled value, 2.0 against 1.25
- [ ] Customer P has the higher scaled value, 30,000 against 5
- [ ] Customer P and customer Q have equal scaled values, 2.0 each
- [x] **Customer Q has the higher scaled value, 2.5 against 2.0** _(Correct Answer)_

### Answer Explanation

Customer P scales to `(90,000 - 60,000) / 15,000 = 2.0`, and customer Q scales to `(11 - 6) / 2 = 2.5`, so Q sits further above its variable's mean once both are on a common scale. Comparing 30,000 with 5 uses the raw gaps from the mean, which depend on each variable's units; removing that dependence is the purpose of scaling. Equal values of 2.0 would require Q to make 10 visits. A value of 1.25 arises from dividing by the variance of 4 instead of the standard deviation of 2.

---

### 40. Question

Cluster profiling of a K-Means result gives these average values per cluster.

| Cluster | Annual spend (INR) | Purchases per month | Basket value (INR) | Loyalty years |
|---|---|---|---|---|
| A | 85,000 | 10 | 1,800 | 7 |
| B | 38,000 | 8 | 500 | 2 |
| C | 36,000 | 2 | 2,100 | 6 |

Marketing wants a campaign that nudges customers who buy often but in small baskets toward larger baskets.

**Which choice is supported by the profile?**

### Options

- [ ] Cluster B, because its average annual spend is the lowest of the three clusters
- [ ] Cluster C, because its average purchase frequency is high while its average basket value is low
- [ ] Cluster A, because its average purchase frequency is high while its average basket value is low
- [x] **Cluster B, because its average purchase frequency is high while its average basket value is low** _(Correct Answer)_

### Answer Explanation

Profiling means reading the average feature values of each cluster. Cluster B averages 8 purchases per month at a basket value of only 500 INR, so it pairs frequent buying with small baskets, which is the behaviour the campaign targets. Cluster C buys only twice a month with large baskets of 2,100 INR, the opposite pattern. Cluster A buys often but its baskets are large at 1,800 INR, so it needs no nudge toward bigger baskets. Cluster B does not have the lowest annual spend, since Cluster C averages 36,000 INR against 38,000 INR.

---

### 41. Question

A product manager asks what a deployed LLM does and does not know.

**Select all of the accurate answers.**

### Options

- [x] **Events after the model's training cutoff date are unknown to it unless supplied during inference** _(Correct Answer)_
- [x] **The knowledge is stored as parameter values learned during pre-training** _(Correct Answer)_
- [ ] A temperature above 1 sharpens the probability distribution over the next token
- [ ] When unsure, the model searches the internet at inference time to fill gaps in its knowledge

### Answer Explanation

An LLM encodes all its knowledge in parameters learned from massive datasets during pre-training, and each model has a training cutoff date, so later events are unknown unless the information is provided during inference or the model is retrained. LLMs do not access external databases or the internet during inference. A temperature above 1 flattens the probability distribution and increases randomness rather than sharpening it, so it does not improve factual recall.

---

### 42. Question

A student preparing data for logistic regression lists claims about min-max and standard scaling.

**Choose all of the claims that are accurate.**

### Options

- [x] **Standard scaling uses `(Xi - μ) / σ` and typically places values between -3 and +3** _(Correct Answer)_
- [ ] Standard scaling squeezes every value into the exact range of 0 to 1
- [x] **Scaling is especially needed for algorithms such as logistic regression and linear regression** _(Correct Answer)_
- [x] **Min-max scaling uses `(Xi - min) / (max - min)` and places values between 0 and 1** _(Correct Answer)_

### Answer Explanation

Min-max scaling subtracts the minimum and divides by the range, which scales values between 0 and 1. Standard scaling subtracts the mean and divides by the standard deviation, so most values land between about -3 and +3. Scaling is critical for algorithms such as logistic regression and linear regression, where coefficient magnitudes are affected by the scale of each variable. Standard scaling does not confine values to 0 to 1; that range belongs to min-max scaling.

---

### 43. Question

A data team documents rules for tidying and combining DataFrames.

**Which rules are accurate? Choose all that apply.**

### Options

- [x] **`df.dropna(how='all')` removes only the rows in which every value is NaN** _(Correct Answer)_
- [x] **`df.drop_duplicates(subset=['email'])` compares only the email column for repeats** _(Correct Answer)_
- [ ] `df['city'].value_counts(normalize=True)` returns each count as a whole number
- [ ] A left merge keeps only the rows whose key appears in both tables

### Answer Explanation

`how='all'` drops only rows made entirely of NaN, and `subset` restricts the duplicate check to the named column. `normalize=True` converts counts to proportions rather than whole numbers, and a left merge keeps every left row, which is what an inner join does not do.

---

### 44. Question

A team enforces a Pydantic model on LLM extractions before the data reaches a ticket system.

**Which statements about the effect of this design are correct?**

### Options

- [ ] Passing validation confirms that every extracted value is factually true to the complaint
- [ ] A validated reply makes `try-except` handling unnecessary in the surrounding pipeline
- [x] **Data that does not match the model is caught early, before it reaches a downstream system** _(Correct Answer)_
- [x] **The model class serves as documentation of the data structure that is expected** _(Correct Answer)_

### Answer Explanation

Pydantic validation provides type safety (errors are caught early before data reaches downstream systems) and the model class works as clear documentation of the expected structure. Validation only checks types and constraints, so it cannot confirm that a value is factually true to the original text. Failures after the maximum retries can still occur, which is why errors must be handled gracefully with `try-except`, logged and marked for manual review.

---

### 45. Question

An insurance company lists problems it wants to solve with data or AI.

**Select all pairings of a problem and the most suitable approach.**

### Options

- [ ] Rejecting every claim form that has an empty policy-number field: a trained classifier
- [x] **Predicting the claim amount that a new policy is likely to generate: regression** _(Correct Answer)_
- [x] **Drafting a personalised renewal reminder for each policyholder: generative AI** _(Correct Answer)_
- [x] **Splitting policyholders into risk groups without predefined labels: clustering** _(Correct Answer)_

### Answer Explanation

Creating new text is the job of generative AI, forecasting a continuous quantity such as a claim amount is regression, and grouping records without predefined labels is clustering, an unsupervised task. Rejecting forms with an empty field is a fixed decision rule, so a rule-based check is enough and no trained classifier is needed.

---

### 46. Question

Given `prices = [120, 450, 89, 310, 275]`, **choose every claim about indexing and iteration that is accurate.**

### Options

- [x] **`range(len(prices))` yields indices 0 to 4** _(Correct Answer)_
- [ ] `prices[-5]` gives the final value, 275
- [x] **`prices[-2]` gives the value 310** _(Correct Answer)_
- [ ] `range(1, 5)` yields indices 0 to 4

### Answer Explanation

Negative indices count from the end, so `-1` is 275 and `-2` is 310, and `range(len(prices))` yields 0, 1, 2, 3 and 4 because the stop value 5 is excluded. `prices[-5]` counts all the way back to the first position, so it gives 120 rather than the final value, which is `prices[-1]`, and `range(1, 5)` starts at 1, so it yields 1 to 4 and skips the first element.

---

### 47. Question

A company FAQ bot must answer using only the FAQ facts it is given, and must direct customers to human support whenever the facts do not contain the answer.

**Which system prompt instruction implements this behaviour?**

### Options

- [ ] Use the facts provided where helpful; if the answer is not present, give your best guess from general knowledge
- [x] **Use only the facts provided; if the answer is not present, say you do not know and suggest contacting support** _(Correct Answer)_
- [ ] Use your general knowledge first; if the facts provided disagree, say you do not know and suggest contacting support
- [ ] Use only the facts provided; if the answer is not present, repeat the question and ask the customer to rephrase it

### Answer Explanation

A knowledge-grounded FAQ system restricts the LLM to the provided facts and, when the answer is absent, makes it say it does not know and suggest contacting support. Allowing a best guess from general knowledge defeats grounding, using general knowledge first reverses the priority, and asking the customer to rephrase never sends them to support when the facts simply lack the answer.

---

### 48. Question

A practitioner sets up a hyperparameter search and writes down several facts about `GridSearchCV`.

**Select every fact that is accurate.**

### Options

- [x] **A grid with 3 values of `n_estimators`, 2 of `max_depth` and 2 of `max_features`, scored with `cv=5`, builds 60 models** _(Correct Answer)_
- [ ] `best_params_` returns the fitted model that is used to make predictions on the test data
- [x] **The mean and standard deviation of the validation scores are calculated for every hyperparameter combination** _(Correct Answer)_
- [x] **The preferred combination has a high mean accuracy together with a low standard deviation across folds** _(Correct Answer)_

### Answer Explanation

The grid holds `3 x 2 x 2 = 12` combinations, and each is trained on 5 fold combinations, so `12 x 5 = 60` models are built behind the scenes. Each combination yields one validation score per fold, from which the mean and standard deviation are computed, and the best combination has a high mean with a low standard deviation, which signals consistency. `best_params_` returns only the dictionary of winning hyperparameter values; the fitted model for test predictions is `best_estimator_`.

---

### 49. Question

A loan model must output the likelihood that an application is approved. Logistic regression passes the linear equation `mx + c` through the sigmoid function.

**What does the sigmoid accomplish?**

### Options

- [ ] Removes the intercept from the equation, giving a model that uses coefficients alone.
- [ ] Forces the output to exactly 0 or 1, giving a label with no threshold involved.
- [x] **Bounds the output between 0 and 1, giving a probability of belonging to class 1.** _(Correct Answer)_
- [ ] Extends the output beyond 1 for large inputs, giving higher scores to larger loan amounts.

### Answer Explanation

The sigmoid `g(x) = 1 / (1 + e⁻ˣ)` approaches 0 for very negative inputs and 1 for very large inputs, so the output always lies between 0 and 1 and can be read as the probability of belonging to class 1. The output is a smooth probability rather than a hard 0 or 1 label, and a cutoff such as the default 0.5 is still applied afterwards to turn it into a class. The intercept stays in the linear equation, and the output never exceeds 1, however large the input.

---

### 50. Question

A dataset has 10,000 observations. First, 15% of them are set aside as a test set that is never touched during tuning. The remaining observations are then used for 4-fold cross-validation, where each fold serves once as the validation set.

**In one iteration of that cross-validation, how many observations are used to train the model? Enter a whole number.**

### Options

- **Correct Answer:** `6375`

### Answer Explanation

Setting aside 15% of 10,000 observations leaves 8,500 for cross-validation. With 4 equal folds each fold holds `8,500 / 4 = 2,125` observations, and in every iteration one fold is the validation set while the other three are the training set, so `3 x 2,125 = 6,375` observations train the model. The test set is never part of any fold.

---

### 51. Question

A K-Means run with K = 2 starts with centroids `c1 = (0, 0)` and `c2 = (10, 10)` on six points: `(1, 2)`, `(3, 1)`, `(2, 4)`, `(8, 9)`, `(9, 7)` and `(7, 8)`. Each point is assigned to its nearest centroid by Euclidean distance, and the centroids are then recalculated.

**What is the sum of the x-coordinate and the y-coordinate of the new centroid of the cluster that started at `c2`? Enter a whole number.**

### Options

- **Correct Answer:** `16`

### Answer Explanation

Distances show that `(1, 2)`, `(3, 1)` and `(2, 4)` lie closer to `(0, 0)`, while `(8, 9)`, `(9, 7)` and `(7, 8)` lie closer to `(10, 10)`; for example `(7, 8)` is about `3.6` from `c2` and about `10.6` from `c1`. The new centroid is the average position of the points in the cluster: `x = (8 + 9 + 7) / 3 = 8` and `y = (9 + 7 + 8) / 3 = 8`, giving `(8, 8)`. The sum of its coordinates is `8 + 8 = 16`.

---

### 52. Question

K-Means produced three centroids at `(1, 2)`, `(6, 6)` and `(9, 1)`. A new customer has the coordinates `(5, 5)`.

**Which cluster is the customer assigned to, and at what Euclidean distance?**

### Options

- [ ] Cluster 1, at a distance of 5
- [x] **Cluster 2, at a distance of about 1.41** _(Correct Answer)_
- [ ] Cluster 3, at a distance of about 5.66
- [ ] Cluster 2, at a distance of 2

### Answer Explanation

The Euclidean distances from `(5, 5)` are `√(16 + 9) = 5` to the first centroid, `√(1 + 1) ≈ 1.41` to the second, and `√(16 + 16) ≈ 5.66` to the third. A new observation joins the cluster whose centroid is nearest, which is the second cluster. The choices naming Cluster 1 or Cluster 3 point to clusters whose centroids are farther away. A distance of 2 is the sum of the coordinate differences to the second centroid, which is not the Euclidean distance formula.

---

### 53. Question

A script calls a chat model with a very small `max_tokens` value. The reply stops in the middle of a sentence, although the HTTP status of the response is 200.

**Which `finish_reason` value does the response most likely carry?**

### Options

- [ ] `429`, indicating that too many requests were sent within a very short time
- [ ] `stop`, indicating that the model completed its generation naturally
- [x] **`length`, indicating that the `max_tokens` limit cut the generation short** _(Correct Answer)_
- [ ] `401`, indicating that the authorization header was missing or invalid

### Answer Explanation

A `finish_reason` of `length` means generation was interrupted by the `max_tokens` limit and the response is incomplete, which matches a reply that stops mid-sentence despite a 200 status. A value of `stop` marks natural completion. The numbers `429` and `401` are HTTP status codes (rate limiting and failed authorization), not `finish_reason` values, and the request itself succeeded.

---

### 54. Question

Table `L` has the keys 1, 2 and 3, one row each. Table `R` has the keys 2, 3, 3 and 4, one row each. The two tables are joined on the key.

**Select every correct statement.**

### Options

- [ ] A RIGHT JOIN of L with R returns 3 rows, and the row for key 4 has NULL in the L columns.
- [x] **A LEFT JOIN of L with R returns 4 rows, and the row for key 1 has NULL in the R columns.** _(Correct Answer)_
- [x] **An INNER JOIN of L with R returns 3 rows: one row for key 2 and two rows for key 3.** _(Correct Answer)_
- [x] **A FULL JOIN of L with R returns 5 rows, and unmatched rows show NULL on the side that lacks the key.** _(Correct Answer)_

### Answer Explanation

Key 2 matches once and key 3 matches twice because `R` holds it twice, so an INNER JOIN returns `1 + 2 = 3` rows. A LEFT JOIN keeps every `L` row, so it returns those 3 matched rows plus the row for key 1 with NULL in the `R` columns, which is 4 rows. A FULL JOIN keeps every row from both tables, so it returns the 3 matched rows, the row for key 1 with NULLs on the `R` side and the row for key 4 with NULLs on the `L` side, which is 5 rows. A RIGHT JOIN keeps every `R` row, so it returns 4 rows, the 3 matched rows plus the row for key 4, and not 3.

---

### 55. Question

Two chains are built to generate a story premise and then an opening line. Each chain is built from its own prompt template, with the same parser and the same `llm` objects shared between them. The premise template contains only the placeholder `{genre}`. The opening-line template contains the placeholder `{premise}` and no other placeholder.

```python
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"genre": genre})
    return premise, opening_line
```

**Which statement about this pipeline is correct?**

### Options

- [ ] The second chain regenerates the premise internally, so passing the genre alone is enough for the pipeline to run
- [x] **The second chain gets `genre` instead of `premise`, so its `{premise}` input is missing and the first output is unused** _(Correct Answer)_
- [ ] The first chain must be invoked after the second one, so the order of the two calls has to be reversed here
- [ ] The two chains share one `llm` and one parser, so both calls return the same text for any input they receive

### Answer Explanation

In a sequential pipeline each step's output becomes the input of the next step. The second chain expects a `premise` value, but the function passes the `genre` again and never uses the `premise` returned by the first chain, so the `{premise}` input is missing and the chain cannot run as intended. Chains do not generate missing inputs on their own, the premise must be produced first (the order of the calls is already right), and sharing `llm` and parser objects does not make different prompts return the same text.

---

### 56. Question

A developer wants an assistant that always answers in one short sentence. The brevity rule must stay separate from the user's text, which arrives as its own message through a `{question}` placeholder.

**Which LangChain component fits?**

### Options

- [ ] A `StrOutputParser`, which attaches the system and human roles to the prompt before sending
- [ ] A `PromptTemplate` built with `from_template`, holding a single plain message string only
- [x] **A `ChatPromptTemplate` built with `from_messages`, keeping the rule and the question apart** _(Correct Answer)_
- [ ] A `ChatOpenAI` instance, which stores the reusable placeholders for all of the prompt text

### Answer Explanation

`ChatPromptTemplate` is the template type for conversation-like prompts with system and human messages, built with `from_messages`. `PromptTemplate` is for simple prompts with a single message. `StrOutputParser` works at the end of a chain to extract the content from the response, and it does not build prompts. `ChatOpenAI` is the connector to the model, not a prompt container.

---

### 57. Question

A team indexes two corpora with a recursive character splitter: short news articles and detailed resumes. It must decide how to size the chunks.

**Which statements about chunking are correct?**

### Options

- [x] **Testing several chunk sizes on each corpus is needed, but no single setting can be assumed in advance** _(Correct Answer)_
- [x] **Larger chunks retain more surrounding context but dilute the specific detail that a narrow question asks about** _(Correct Answer)_
- [ ] A chunk size tuned for news articles can be reused for resumes, but the retrieval quality then stays the same
- [x] **Smaller chunks return more precise context but may miss information that spans a broader passage** _(Correct Answer)_

### Answer Explanation

Smaller chunks give more precise context but may miss broader information, larger chunks retain more context but dilute specific information, and because no single chunking method works universally, different document types such as news articles and resumes call for different approaches that must be found by testing different chunk sizes. The claim that a size tuned for one corpus carries over unchanged to another contradicts this.

---

### 58. Question

A student proposes removing the positional embeddings from the next-token prediction pipeline, arguing that token embeddings already carry everything the transformer needs.

**What does the pipeline lose?**

### Options

- [ ] The vocabulary-sized output vector, so the softmax step cannot assign a probability to each possible token
- [x] **The word-order information, so identical words in a different order are no longer told apart by their position** _(Correct Answer)_
- [ ] The numerical form of the text, so the input can no longer be converted into embeddings at all
- [ ] The temperature control, so the randomness of the token selection can no longer be adjusted by users

### Answer Explanation

Positional embeddings add position information to the token embeddings so that word order is maintained; without them the transformer sees the same set of embeddings regardless of order. The vocabulary-sized output and the softmax probabilities come from the transformer's output stage, tokenization creates the numerical representation before any embeddings exist, and temperature acts when a token is selected from the probabilities, so none of these depends on positional embeddings.

---

### 59. Question

An e-commerce team extracts the customer name, order number and issue category from complaints with an LLM and writes the result straight into a ticket-management database that requires an integer order number and one of four fixed categories.

**Which design best protects the database from malformed LLM output?**

### Options

- [ ] Pass the reply through a string output parser, and trust that the LLM kept to the four category names without any check
- [ ] Ask the LLM in the prompt to reply with JSON, and insert whatever text comes back into the database without any schema check at all
- [ ] Raise the temperature to its highest value, and let the LLM vary its replies until one of them looks correctly formatted
- [x] **Define a Pydantic model with an integer order number and a `Literal` category, and enforce it on the LLM reply with Instructor** _(Correct Answer)_

### Answer Explanation

External systems such as databases need consistent, predictable formats. A Pydantic model with typed fields and a `Literal` category defines and validates the structure, and Instructor enforces that schema on the LLM response, retrying on validation failure, so malformed data is caught before it reaches the database. A prompt asking for JSON without any check is unvalidated. A higher temperature increases variability and does not enforce structure. A string output parser only extracts the text content and validates nothing.

---

### 60. Question

A trainee reviews notes on function design, Boolean logic and number handling.

**Choose every note that is accurate.**

### Options

- [ ] The comparison `0.1 + 0.2 == 0.3` evaluates to `True`, with no rounding error
- [x] **`not (A or B)` gives the same truth value as `(not A) and (not B)`** _(Correct Answer)_
- [x] **`return` lets a result be stored in a variable, while `print` only displays it** _(Correct Answer)_
- [ ] A set keeps its elements in the order they were inserted when it is printed

### Answer Explanation

`return` passes the result back so it can be assigned or reused, whereas `print` only shows text, and De Morgan's law gives `not (A or B) = (not A) and (not B)`. Because decimals are stored in binary, `0.1 + 0.2` is not exactly `0.3`, so the comparison is `False`, and sets are unordered collections that do not preserve insertion order when printed.

---

### 61. Question

A housing model is evaluated with R², using features that are highly correlated with one another.

**Select every correct statement.**

### Options

- [ ] R² depends on the scale of the target variable in the same way that MAE and MSE do.
- [x] **A negative R² means the model performs worse than simply predicting the average of the target.** _(Correct Answer)_
- [ ] With highly correlated features, ordinary linear regression gives coefficients that stay stable across samples.
- [x] **An R² of 1 corresponds to perfect predictions, and an R² of 0 corresponds to average performance.** _(Correct Answer)_

### Answer Explanation

`R² = 1 - (SSR / SST)` equals 1 for perfect predictions, 0 for performance equal to predicting the average, and below 0 when the model is worse than that average. Unlike MAE and MSE, whose values depend on the scale of the target variable, R² is scale-independent, which is why it is preferred for judging a regression model without knowing the range of the target. With highly correlated features, ordinary linear regression assigns arbitrary, unstable coefficients, so the same feature can receive very different weights on different random samples of the data.

---

### 62. Question

`customers(customer_id, name, city)` holds Ravi (1, Pune), Sana (2, Pune), Tara (3, Delhi) and Uday (4, Delhi). `orders(order_id, customer_id, amount, status)` holds (1, 1, 400, 'completed'), (2, 1, 300, 'completed'), (3, 2, 600, 'completed'), (4, 2, 400, 'cancelled'), (5, 3, 250, 'completed'), (6, 3, 300, 'completed') and (7, 4, 520, 'completed'). A query runs:

```sql
SELECT c.city, c.name, SUM(o.amount) AS total
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'completed'
GROUP BY c.city, c.name
ORDER BY total DESC;
```

**In the result, which customer has the highest total in each city?**

### Options

- [ ] Pune: Ravi; Delhi: Uday
- [ ] Pune: Sana; Delhi: Tara
- [ ] Pune: Sana; Delhi: Uday
- [x] **Pune: Ravi; Delhi: Tara** _(Correct Answer)_

### Answer Explanation

The `WHERE` filter removes the cancelled order before grouping, so the totals are Ravi 700, Sana 600, Tara 550 and Uday 520. Ravi leads Pune because `400 + 300` is more than Sana's single completed order of 600, and Tara leads Delhi because `250 + 300` is more than Uday's single order of 520. Picking Sana would come from counting the cancelled 400 as well, which gives her 1000, or from looking at the largest single order instead of the total. Picking Uday for Delhi comes from the same largest-single-order mistake.

---

### 63. Question

```python
import pandas as pd
a = pd.DataFrame({"id": [1, 2], "v": [10, 20]})
b = pd.DataFrame({"id": [3, 4], "v": [30, 40]})
c = pd.concat([a, b])
x = c.reset_index()
y = c.reset_index(drop=True)
print(x.shape, y.shape, c.index.tolist())
```

**What is printed?**

### Options

- [ ] `(4, 3) (4, 2) [0, 1, 2, 3]`
- [x] **`(4, 3) (4, 2) [0, 1, 0, 1]`** _(Correct Answer)_
- [ ] `(4, 2) (4, 2) [0, 1, 0, 1]`
- [ ] `(4, 3) (4, 3) [0, 1, 0, 1]`

### Answer Explanation

`pd.concat` stacks the two frames row-wise into 4 rows and, without `ignore_index`, keeps the original labels, so the index is `0, 1, 0, 1`. `reset_index()` with the default `drop=False` turns the old index into a new column, giving 3 columns, while `drop=True` discards it and keeps the 2 original columns.

---

### 64. Question

Consider the following table.

```python
import pandas as pd
df = pd.DataFrame({"city":   ["Pune", "Delhi", "Pune", "Mumbai", "Delhi", "Pune", "Mumbai", "Delhi"],
                   "amount": [420, 350, 380, 500, 410, 450, 520, 390]})
big = df[df["amount"] > 380]
share = big["city"].value_counts(normalize=True)["Pune"] * 100
```

**What is the value of `share`, rounded to 2 decimal places?**

### Options

- **Correct Answer:** `33.33` _(Accepted range: 33.32 to 33.34)_

### Answer Explanation

The condition `amount > 380` keeps six rows: 420 (Pune), 500 (Mumbai), 410 (Delhi), 450 (Pune), 520 (Mumbai) and 390 (Delhi), because 380 itself is excluded. Pune appears 2 times out of 6, and `value_counts(normalize=True)` returns that as the proportion `0.3333`, which becomes `33.33` percent after multiplying by 100.

---

### 65. Question

`customers(customer_id, name, city, tier)` and `orders(order_id, customer_id, product_id, amount, status)` are stored in separate tables. A report needs the names of customers who have placed at least one order, whatever its status, and the analyst prefers a subquery to a join.

**Which query does this?**

### Options

- [ ] `SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'completed');`
- [x] **`SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders);`** _(Correct Answer)_
- [ ] `SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders);`
- [ ] `SELECT name FROM customers WHERE customer_id IN (SELECT order_id FROM orders);`

### Answer Explanation

The subquery returns every `customer_id` that appears in `orders`, and `IN` keeps the customers whose ID is in that list, which gives everyone with at least one order of any status. Adding the status filter narrows the result to customers with a completed order, so customers whose orders were all cancelled or pending would be missed. `NOT IN` reverses the test and lists customers with no orders. Comparing `customer_id` with `order_id` matches unrelated columns, so the result does not describe ordering customers at all.

---

### 66. Question

In an Orders sheet, order status is in `F2:F11` and order amount is in `E2:E11`.

**Which formula gives the average order value for completed orders only?**

### Options

- [x] **`=AVERAGEIF(F2:F11, "Completed", E2:E11)`** _(Correct Answer)_
- [ ] `=AVERAGEIF(E2:E11, "Completed", F2:F11)`
- [ ] `=SUMIF(F2:F11, "Completed", E2:E11)/COUNTA(F2:F11)`
- [ ] `=AVERAGEIF(F2:F11, "Completed", F2:F11)`

### Answer Explanation

`AVERAGEIF` takes the range to test, the criteria, and then the range to average, so testing the Status column for `"Completed"` and averaging the Amount column gives the average completed-order value. Swapping the first and last ranges tests the amounts for the word Completed and finds no match, and using the Status range as the range to average asks for the average of text, so neither returns a number. Dividing the completed total by `COUNTA` of the whole Status column divides by every order, not only the completed ones, and understates the average.

---

### 67. Question

Consider the standard textbook description of a K-Means run on customer data.

**Which of the following describe how the algorithm proceeds? (Select all that apply.)**

### Options

- [x] **After assignment, each new centroid is the average position of all points in its cluster** _(Correct Answer)_
- [ ] Each iteration recomputes distances but keeps the centroids fixed until the very last step
- [x] **The iterations stop when assignments no longer change or the maximum number of iterations is reached** _(Correct Answer)_
- [x] **The initial centroids are K points selected at random in the feature space** _(Correct Answer)_

### Answer Explanation

K-Means begins by choosing K random points as centroids, assigns every point to its nearest centroid using Euclidean distance, and then recomputes each centroid as the average position of the points in its cluster. These two steps repeat until the cluster assignments no longer change or the iteration cap, 300 by default, is hit. Centroids are recalculated in every iteration; leaving them fixed until the end would mean the assignments could never change.

---

### 68. Question

```python
def delivery_charge(distance_km):
    charge = 40 + 5 * distance_km
    print(charge)

fee = delivery_charge(12)
total = fee + 50
```

The developer wants `total` to be the delivery charge plus 50. The value 100 appears on the screen when `delivery_charge(12)` runs, yet `total` is not the intended number.

**Which option correctly diagnoses the problem and gives the fix?**

### Options

- [ ] The function returns the charge but it is discarded; change the last line to `total = print(fee) + 50`
- [x] **The function only displays the charge and returns nothing; replace `print(charge)` with `return charge`** _(Correct Answer)_
- [ ] The charge reaches `fee` but only as text; wrap `fee` in `int()` first, then add 50 to the result
- [ ] The function cannot see `charge` from outside; declare `charge` above the function so the caller reads it

### Answer Explanation

Because the function body only prints, the value 100 goes to the screen and nothing is sent back, so `fee` does not hold the charge and cannot be used in the addition. Replacing `print(charge)` with `return charge` lets the result be assigned to a variable and used further. The fee is not text, `print(fee)` does not produce a usable number, and declaring `charge` outside the function would not make the call itself return a value.

---

### 69. Question

A support team uses a zero-shot prompt to label tickets as low, medium or high urgency and gets inconsistent labels.

**Which change most directly improves consistency?**

### Options

- [ ] Remove the output-format line from the prompt before each ticket is labelled by the model
- [ ] Ask the model to reason step by step in detail before it gives each label
- [ ] Raise the temperature above 1 in the call before each ticket is labelled
- [x] **Add two or three labelled example tickets to the prompt before the new ticket** _(Correct Answer)_

### Answer Explanation

Few-shot prompting places labelled examples before the new task, so the model learns the pattern from them and produces more accurate and consistent labels, much like training data in classical machine learning. Chain-of-thought is meant for multi-step reasoning and lengthens outputs and token use, so it is unnecessary for a simple classification task. A higher temperature makes the output more random, the opposite of what consistency requires. Removing the output-format line leaves the response format unspecified, which is a listed common mistake.

---

### 70. Question

A LangChain workflow turns a customer message into a structured support ticket.

**Which sequence of components, from input to result, forms this workflow?**

### Options

- [ ] A prompt template first, then a Pydantic output parser, and finally the LLM
- [ ] A Pydantic output parser first, then the prompt template, and finally the LLM
- [ ] The LLM first, then a Pydantic output parser, and finally the prompt template
- [x] **A prompt template first, then the LLM, and finally a Pydantic output parser** _(Correct Answer)_

### Answer Explanation

The workflow formats the input with a prompt template, sends the formatted prompt to the LLM, and then parses the LLM reply into a typed object with the Pydantic output parser: Prompt Template, then LLM, then Output Parser. The other orders would feed a parser with a prompt instead of an LLM reply or would ask the LLM to answer before any prompt exists.

---

### 71. Question

A regression model is being compared using MAE, MSE and RMSE on a test set.

**Select every correct statement.**

### Options

- [x] **RMSE takes the square root of MSE and expresses the error in the same units as the target variable.** _(Correct Answer)_
- [ ] RMSE is obtained by squaring MSE and expresses the error in squared units of the target variable.
- [x] **MAE averages the absolute differences between predicted and actual values and involves no squaring.** _(Correct Answer)_
- [x] **MSE averages the squared differences between predicted and actual values and is zero only for perfect predictions.** _(Correct Answer)_

### Answer Explanation

RMSE is the square root of MSE, which brings the error back to the original units of the target variable. RMSE is therefore not the square of MSE; the relationship runs the other way round. MAE is the average of the absolute differences between predicted and actual values, so no squaring is involved. MSE averages the squared differences, and it equals zero only when every prediction matches its actual value.

---

### 72. Question

A team designs its evaluation plan and records several rules about validation, test and fold usage.

**Which of those rules are right? (Select all that apply.)**

### Options

- [x] **The validation set is used for hyperparameter tuning while the test set stays untouched until the end** _(Correct Answer)_
- [ ] A single 80-20 train-test split is enough to show the true performance of a model on unseen data
- [x] **In k-fold cross-validation, similar accuracy scores across all the folds are a sign of a consistent model** _(Correct Answer)_
- [ ] Stratified k-fold is meant for balanced data rather than for imbalanced data with skewed classes

### Answer Explanation

Hyperparameters are tuned on a validation set, and the test set is kept completely separate until the final evaluation, which prevents leakage and gives an unbiased estimate. In k-fold cross-validation, model performance should be consistent across folds, so similar accuracy scores in every fold indicate a stable model. Trusting a single test set is unreliable because it may not represent true performance, which is the reason cross-validation is used. Stratified k-fold is the improvement for imbalanced data, where it keeps each fold's class distribution proportional, rather than a tool for balanced data.

---

### 73. Question

An analyst prepares search grids for a decision tree and for a logistic regression.

**Mark all of the planning notes that are sound.**

### Options

- [x] **A grid for logistic regression can vary the regularization parameter `C` over values from 0.01 to 100** _(Correct Answer)_
- [ ] A grid for logistic regression is mainly built from `max_depth` and `min_samples_leaf` values
- [ ] Grid search finds the globally best hyperparameters, including values outside the grid tested
- [x] **A grid for a single decision tree can vary `max_depth` but has no `n_estimators` entry** _(Correct Answer)_

### Answer Explanation

A decision tree is a single tree, so `n_estimators` does not apply and its grid covers `max_depth`, `min_samples_split` and `min_samples_leaf`. Logistic regression is tuned through the regularization parameter `C`, with values such as `0.01, 0.1, 1, 10` and `100`, which controls complexity and helps reduce overfitting. Grid search can only find the best combination within the grid that was defined, so values outside it are never examined. The `max_depth`, `min_samples_split` and `min_samples_leaf` entries are decision-tree hyperparameters, so they do not form the main grid for logistic regression.

---

### 74. Question

A dataset has 500 observations, with 80% in class 0 and 20% in class 1. Stratified 5-fold cross-validation is used.

**What does each validation fold contain?**

### Options

- [ ] 100 observations, of which the class 0 and class 1 counts vary freely between folds
- [x] **100 observations, of which about 80 are class 0 and about 20 are class 1** _(Correct Answer)_
- [ ] 125 observations, of which about 100 are class 0 and about 25 are class 1
- [ ] 100 observations, of which exactly 50 are class 0 and exactly 50 are class 1

### Answer Explanation

Five equal folds of 500 observations hold 100 observations each, and stratification maintains the class distribution in every fold, so each fold carries about 80 observations of class 0 and about 20 of class 1. Letting the class counts vary freely describes plain k-fold, which is what stratification improves upon for imbalanced data. A fold of 125 observations would come from four folds rather than five. Forcing a 50/50 split would distort the 80/20 distribution that stratified folds are meant to preserve.

---

### 75. Question

An analyst builds a chain that answers questions about a sales DataFrame by having an LLM generate Pandas code. The system prompt tells the LLM to return only the exact Python expression.

**Which steps belong in this workflow?**

### Options

- [x] **Pass the column names of the DataFrame to the chain together with the question** _(Correct Answer)_
- [x] **Run the single-line expression returned by the LLM through `eval()` to obtain the answer** _(Correct Answer)_
- [x] **Pass a few sample rows, converted to dictionary format, to the chain together with the question** _(Correct Answer)_
- [ ] Let the LLM assign its generated expression to a variable that is read back later

### Answer Explanation

The workflow extracts the column names, converts sample rows to dictionary format, passes both with the question to the chain, and executes the generated single-line expression with `eval()`. The system prompt asks for only the exact Python expression, so letting the LLM assign its expression to a variable runs against the design.

---

### 76. Question

A pipe-separated file at `/content/orders.txt` has many columns. Only `order_id`, `order_date` and `amount` are needed, and `order_date` must load as a real date.

**Which call achieves this?**

### Options

- [ ] `pd.read_csv('/content/orders.txt', sep='|', usecols=['order_id', 'order_date', 'amount'], parse_dates=['amount'])`
- [ ] `pd.read_csv('/content/orders.txt', sep=',', usecols=['order_id', 'order_date', 'amount'], parse_dates=['order_date'])`
- [ ] `pd.read_csv('/content/orders.txt', sep='|', usecols=['order_id', 'order_date', 'amount'], dtype={'order_date': 'object'})`
- [x] **`pd.read_csv('/content/orders.txt', sep='|', usecols=['order_id', 'order_date', 'amount'], parse_dates=['order_date'])`** _(Correct Answer)_

### Answer Explanation

`sep='|'` tells the reader that the columns are split by pipes, `usecols` limits loading to the three needed columns, and `parse_dates=['order_date']` converts that column to a datetime. A comma separator would leave each row as a single column, `dtype` with `object` keeps the dates as plain strings, and `parse_dates` on the `amount` column converts the wrong field.

---

### 77. Question

**Which expression gives the same result as `not (is_weekend and is_holiday)` for every combination of `True` and `False` values?**

### Options

- [x] **`(not is_weekend) or (not is_holiday)`** _(Correct Answer)_
- [ ] `(not is_weekend) and (not is_holiday)`
- [ ] `(not is_weekend) or is_holiday`
- [ ] `is_weekend and (not is_holiday)`

### Answer Explanation

De Morgan's law states that `not (A and B)` equals `(not A) or (not B)`: the combined condition fails whenever at least one part is `False`. Joining the two negations with `and` is the law for `not (A or B)`, and the other two expressions mix negated and plain terms, so they differ from the original for some inputs.

---

### 78. Question

A categorical pipeline for the `City` and `Plan Type` columns is being designed.

**Select every correct statement.**

### Options

- [ ] Calling `fit` on the test set is the recommended way to learn the imputation values and the encoded categories.
- [x] **A most-frequent imputer fills each missing city with the city that occurs most often in the training data.** _(Correct Answer)_
- [x] **One-hot encoding converts text categories into binary numeric columns that machine learning models can process.** _(Correct Answer)_
- [ ] The categorical pipeline applies one-hot encoding first and the most-frequent imputer second, in that order.

### Answer Explanation

A most-frequent strategy fills missing categorical values with the most common category, learned from the training data. One-hot encoding turns each text category into binary columns, which is necessary because machine learning models need numerical input. In the categorical pipeline the imputer comes first and the one-hot encoder second, because the encoder should receive complete data, so the reversed order is wrong. Transformation parameters are learned with `fit` on the training data only, and fitting on the test set would let test information leak into the preprocessing.

---

### 79. Question

A developer writes `class SupportTicket(BaseModel)` with typed attributes `customer_name`, `order_number` and `issue_description`.

**What does inheriting from `BaseModel` give this class?**

### Options

- [x] **Automatic type validation plus built-in methods for JSON serialization and deserialization** _(Correct Answer)_
- [ ] Automatic retries of the LLM request whenever the model returns values that fail the type checks
- [ ] Automatic connection to the Open Router service using the key that is kept in the notebook secrets
- [ ] Automatic storage of every created ticket as a new row inside a table of a database server

### Answer Explanation

Pydantic's `BaseModel` is the base class from which models inherit, and inheriting it gives the class automatic type validation and built-in JSON serialization and deserialization methods. Automatic retries are a feature of the Instructor library, not of `BaseModel`. Connecting to Open Router depends on the client configuration and key, and creating an instance is only comparable to a database row, it does not write one.

---

### 80. Question

Gradient descent for linear regression minimizes a squared-error loss rather than an absolute-error loss.

**Which statement about the squared-error loss is correct?**

### Options

- [ ] It handles negative differences while absolute error cannot, and it gives large residuals less influence than absolute error does.
- [x] **It has better mathematical properties for differentiation, and it gives large residuals more influence on the loss than absolute error does.** _(Correct Answer)_
- [ ] It is less sensitive to outliers than absolute error is, and it has better mathematical properties for differentiation.
- [ ] It yields the same gradients as absolute error does, and it gives large residuals the same influence as absolute error does.

### Answer Explanation

Squaring each error removes the sign problem and gives a loss with better mathematical properties for differentiation, which makes the gradient easy to compute and is also supported by maximum likelihood reasoning. Because the errors are squared, large residuals count for more than small ones, so squared-error metrics are more sensitive to outliers than absolute-error ones. Absolute error also handles negative differences, so that is not what separates the two, squared error is not less sensitive to outliers, and the two losses give different gradients and different influence for large residuals.

---

### 81. Question

An `orders` table with 500 rows and a `customers` table that lists only some customers must be combined on `customer_id`. All 500 orders must stay in the result with customer details filled in wherever a match exists, and customers without any orders must not appear.

**Which join type should be used with the `orders` table on the left?**

### Options

- [ ] Outer join
- [ ] Inner join
- [ ] Right join
- [x] **Left join** _(Correct Answer)_

### Answer Explanation

A left join keeps all rows of the left table, here the orders, and adds right-table details where a match exists, so unmatched customers do not appear. An inner join would drop orders with no matching customer, a right join would keep every customer including those with no orders, and an outer join would keep unmatched rows from both tables.

---

### 82. Question

```python
items = ["pen", "ink", "pad"]
items.append("cap")
items.insert(1, "nib")
last = items.pop()
items.remove("ink")
print(items, last, len(items))
```

**What is printed?**

### Options

- [ ] `['pen', 'nib', 'pad', 'cap'] cap 4`
- [ ] `['nib', 'pad', 'cap'] pen 3`
- [ ] `['pen', 'pad', 'cap'] nib 3`
- [x] **`['pen', 'nib', 'pad'] cap 3`** _(Correct Answer)_

### Answer Explanation

After `append` the list is `pen, ink, pad, cap`. `insert(1, "nib")` places `nib` at position 1, giving `pen, nib, ink, pad, cap`. `pop()` removes and returns the last element, `cap`, and `remove("ink")` deletes the first occurrence of `ink`, leaving `pen, nib, pad` with a length of 3. The other outputs assume that `pop` takes the first element, that `insert` adds at the end, or that `pop` leaves the element in the list.

---

### 83. Question

A team has a labelled dataset and wants tuned hyperparameters together with an unbiased final score.

**Which order of steps fits that goal?**

### Options

- [ ] Run `GridSearchCV` with cross-validation on all rows, pick the best settings, then score the best model on a test set drawn from those rows
- [x] **Remove leakage variables, hold out a test set, run `GridSearchCV` on the training part, then score the best model once on the test set** _(Correct Answer)_
- [ ] Hold out a test set, run `GridSearchCV` on the test set to choose the settings, then score the best model on the training part
- [ ] Run `GridSearchCV` on the training part, check the test score for every setting, then keep the setting with the highest test score

### Answer Explanation

The complete workflow cleans the data and removes leakage variables, separates a test set, applies cross-validation and `GridSearchCV` only to the training data, and evaluates the best model once on the holdout test set. Tuning on all rows lets the test rows influence the choice of settings, so the final score is no longer unbiased. Using the test set to choose settings and the training part for the final score reverses the roles of the two sets. Checking the test score for every setting and keeping the best turns the test set into a tuning set, which is the role of validation data.

---

### 84. Question

A retailer has three years of monthly sales for each store, along with festival and season columns. It wants a model that predicts next month's sales value, in INR, for each store.

**How should the problem be framed?**

### Options

- [ ] Target: festival flag; supervised classification.
- [ ] Target: monthly sales value; supervised classification.
- [x] **Target: monthly sales value; supervised regression.** _(Correct Answer)_
- [ ] No target column; unsupervised clustering of stores.

### Answer Explanation

The quantity to predict is the monthly sales value, which becomes the target variable, and because it is a continuous number with an uncountably large range of possible values the task is supervised regression. Classification would require a finite set of categories, the festival column is an input feature rather than the thing to predict, and clustering applies only when there is no label to predict, which is not the case here.

---

### 85. Question

```python
def decide(age, income, has_pan, blacklisted):
    if age >= 21:
        if income >= 25000 and has_pan:
            if not blacklisted:
                return "Approved"
            return "Rejected"
        return "Review"
    return "Rejected"
```

**Which applicant receives the result `"Review"` from this function?**

### Options

- [x] **age 28, income 22000, has_pan True, blacklisted False** _(Correct Answer)_
- [ ] age 19, income 40000, has_pan True, blacklisted False
- [ ] age 35, income 60000, has_pan True, blacklisted True
- [ ] age 25, income 25000, has_pan True, blacklisted False

### Answer Explanation

`"Review"` is returned only when the applicant is at least 21 but fails the income-and-PAN test. The applicant aged 28 passes the age check, and an income of 22000 is below 25000, so the inner block is skipped and `"Review"` is returned. The applicant aged 19 fails the first check and is rejected, the applicant who is blacklisted passes both checks and is rejected inside the innermost block, and the applicant with income exactly 25000 meets the `>=` boundary and is approved.

---

### 86. Question

A model predicts whether a customer will cancel a subscription within 30 days. One input column, `cancellation_reason`, is filled in only after a customer has cancelled, and cross-validation accuracy comes out close to 1.0.

**What is the most likely explanation?**

### Options

- [ ] Class imbalance, because the folds were not stratified before the scores were computed for each fold
- [ ] Overfitting, because too few folds were used in the cross-validation of the model on the training data
- [ ] Underfitting, because the model is too simple to separate the two target classes of customers cleanly
- [x] **Data leakage, because the column is known only after the target event and so reveals the outcome** _(Correct Answer)_

### Answer Explanation

A feature that exists only after the target event occurs directly or indirectly reveals the target, so the model looks nearly perfect during evaluation but cannot use that information in real prediction. Accuracy close to 1.0 is the typical symptom, in contrast with the lower realistic accuracy once such a variable is removed. Too few folds makes estimates less reliable but does not produce a near-perfect score. Underfitting would lower accuracy rather than raise it to 1.0. Imbalanced folds can distort individual fold scores, yet they do not explain an almost perfect result across validation.

---

### 87. Question

Two NumPy arrays are created as shown.

```python
import numpy as np
a = np.arange(5, 50, 7)
b = np.linspace(10, 40, 4)
```

**Evaluate `a[-2] + b[1] - len(a)` and give the result as an integer.**

### Options

- **Correct Answer:** `53`

### Answer Explanation

`np.arange(5, 50, 7)` produces `5, 12, 19, 26, 33, 40` and `47`, because the stop value is never reached, so `len(a)` is `7` and `a[-2]` is `40`. `np.linspace(10, 40, 4)` produces 4 equally spaced values including both ends, namely `10, 20, 30` and `40`, so `b[1]` is `20`. The result is `40 + 20 - 7 = 53`.

---

### 88. Question

A regression model has 40 input features, and the team suspects many of them are irrelevant. They want a regularization method that can drop the useless features automatically by setting their coefficients exactly to zero.

**Which method fits?**

### Options

- [ ] Ridge (L2), which can shrink coefficients exactly to zero.
- [x] **Lasso (L1), which can shrink coefficients exactly to zero.** _(Correct Answer)_
- [ ] Ridge (L2), which shrinks coefficients toward zero but never to zero.
- [ ] Plain linear regression, which leaves every coefficient unpenalized.

### Answer Explanation

Lasso adds an L1 penalty, the sum of absolute coefficients times lambda, and this penalty can drive coefficients exactly to zero, so it performs automatic feature selection. Ridge adds an L2 penalty on the squared coefficients, which shrinks them toward zero but never makes them exactly zero, so every feature stays in the model; describing Ridge as able to reach exactly zero is the common mix-up. Plain linear regression has no penalty at all, so it neither shrinks nor removes any feature.

---

### 89. Question

A Recursive Character Text Splitter is configured with a chunk size of 300 characters and a chunk overlap of 50 characters.

**What is the purpose of the overlap?**

### Options

- [ ] It adds extra dimensions to the embedding that is produced for every chunk of the document
- [ ] It caps every chunk at fifty characters so that each embedding stays small and cheap to store
- [ ] It lets the embedding model reuse one shared vector for several consecutive neighbouring chunks
- [x] **It keeps neighbouring chunks continuous so that context is not cut abruptly at a chunk boundary** _(Correct Answer)_

### Answer Explanation

Chunk overlap repeats a few characters from the end of one chunk at the start of the next, which maintains continuity and prevents abrupt context cuts at boundaries. It does not shrink chunks to the overlap length (chunk size sets the length), it does not make chunks share a vector (each chunk gets its own embedding), and it has no effect on the number of embedding dimensions, which is fixed by the embedding model.

---

### 90. Question

An application sets a different temperature for each of its LLM tasks.

**Which pairs of task and setting are sensible?**

### Options

- [ ] Creative story premises at a temperature near 0, and consistent FAQ wording at a temperature near 1.5
- [ ] Reproducible report summaries at a temperature near 2, and ticket field extraction at a temperature near 0
- [x] **Ticket field extraction at a temperature near 0, and story premise generation at a temperature near 1.5** _(Correct Answer)_
- [x] **Consistent FAQ wording at a temperature near 0, and creative marketing taglines at a temperature near 1.5** _(Correct Answer)_

### Answer Explanation

Low temperature (near 0) gives more deterministic, consistent responses, which suits structured extraction and consistent FAQ wording, while high temperature gives more creative, varied responses, which suits story premises and taglines. The other pairings each contain a mismatch: reproducible summaries need a low temperature rather than 2, and in the last pairing creative premises need a high temperature rather than 0 while consistent FAQ wording needs a low one rather than 1.5.

---

### 91. Question

A query runs on the completed orders:

```sql
SELECT order_id, customer_id, amount,
       RANK() OVER (ORDER BY amount DESC) AS overall_rank,
       RANK() OVER (PARTITION BY customer_id ORDER BY amount DESC) AS customer_rank
FROM orders
WHERE status = 'completed';
```

The completed orders `(order_id, customer_id, amount)` are `(1, 'A', 900)`, `(2, 'A', 900)`, `(3, 'A', 400)`, `(4, 'B', 900)`, `(5, 'B', 300)` and `(6, 'C', 400)`.

**Which statement about the result is correct?**

### Options

- [ ] Order 3 gets `overall_rank` 3 and `customer_rank` 2.
- [x] **Order 3 gets `overall_rank` 4 and `customer_rank` 3.** _(Correct Answer)_
- [ ] Order 5 gets `overall_rank` 5 and `customer_rank` 2.
- [ ] Order 6 gets `overall_rank` 4 and `customer_rank` 2.

### Answer Explanation

`RANK` leaves gaps after ties. Across all orders, three orders share the amount 900 and all get rank 1, so the next amount, 400, gets rank 4, and both orders 3 and 6 are tied there, while the amount 300 of order 5 gets rank 6. Within customer A, the two 900 orders tie at rank 1 and the 400 order gets rank 3. Customer B's 300 order is second in its own partition, and customer C's only order is first in its partition. The option that gives order 3 an overall rank of 3 and a customer rank of 2 treats ties as a dense ranking, order 5 has an overall rank of 6 rather than 5, and order 6 is first, not second, within customer C.

---

### 92. Question

A company's leave and reimbursement policies change every month. It wants its support chatbot to answer from the latest policy documents without paying for fresh model training each time.

**Which approach fits this need?**

### Options

- [ ] Increase the temperature setting so the LLM produces more varied answers about the current policies
- [ ] Retrain the LLM on the new policy documents at the start of every single month so it remembers them
- [x] **Retrieve relevant policy passages for each question and hand them to the LLM as its only context** _(Correct Answer)_
- [ ] Embed the user's question on its own and let the LLM answer from what it remembers of older policies

### Answer Explanation

Retrieval Augmented Generation works like an open-book exam: relevant document chunks are retrieved and supplied as context, and the LLM answers using only that material, so new policy documents only need to be chunked, embedded and stored. Retraining an LLM on new documents is cost-prohibitive to repeat monthly. A higher temperature only adds randomness and brings no new knowledge. Embedding the question alone gives the LLM no policy text to rely on, so it would answer from outdated memory.

---

### 93. Question

A team's chain uses a `ChatOpenAI` instance as its `llm` component, together with a prompt template and an output parser. Management asks to try an Anthropic model instead.

**Which statements about this change are correct?**

### Options

- [ ] The authorization headers and the JSON payload must be rebuilt by hand for the new provider
- [x] **The same prompt template and output parser can be reused with the new model** _(Correct Answer)_
- [x] **The change relies on the modularity that lets components be swapped without rewriting the prompts** _(Correct Answer)_
- [x] **The `llm` component can be replaced with `ChatAnthropic` while the rest of the chain stays as written** _(Correct Answer)_

### Answer Explanation

LangChain components are modular: for Anthropic models `ChatAnthropic` is used instead of `ChatOpenAI`, while the prompt template, the pipe composition and the output parser remain reusable. Building authorization headers and payloads by hand is the manual approach that LangChain abstracts away.

---

### 94. Question

An internal assistant answers HR questions from many documents. Auditors now require every answer to show which source document, and which chunk of it, supported the reply. The vector store already holds each chunk's embedding and original text.

**What should additionally be stored with each chunk to satisfy this requirement?**

### Options

- [ ] A creation-date metadata field alone, which distinguishes each stored chunk from all the others
- [ ] Unit-normalized copies of the chunk vectors, which identify the document that produced each one
- [ ] The similarity score of each retrieved chunk, which identifies the document that produced it
- [x] **Metadata fields such as document ID and chunk ID, which trace each chunk back to its origin** _(Correct Answer)_

### Answer Explanation

Metadata stored alongside the embeddings, such as document ID and chunk ID, tracks the origin of every retrieved chunk, so the answer can cite its source. Normalized vectors only speed up similarity calculations and carry no source information. A similarity score is computed per query and says how close a chunk is, not where it came from. A creation date can be part of metadata but cannot tell apart chunks of one document created together.

---

### 95. Question

`units` is a NumPy array with one row per store and one column per month.

**Which expression gives the row index of the store with the highest total units over all months?**

### Options

- [x] **`units.sum(axis=1).argmax()`** _(Correct Answer)_
- [ ] `units.sum(axis=0).argmax()`
- [ ] `units.sum(axis=1).max()`
- [ ] `units.sum(axis=0).max()`

### Answer Explanation

`sum(axis=1)` collapses the columns and produces one total per store, and `argmax` then returns the position of the largest total, which is the store index. `sum(axis=0)` produces one total per month, so its `argmax` would be a month index, and `max` returns the highest total itself rather than the position where it occurs.

---

### 96. Question

A team fits ordinary linear regression to a 0/1 loan outcome and gets predictions of 1.3 for one applicant and -0.2 for another. They then switch to logistic regression on the same features.

**Which statement about the switch is correct?**

### Options

- [ ] The sigmoid maps each linear score into the range 0 to 1, giving values read as class-1 probabilities, with 0.5 at a score of 1.
- [ ] The sigmoid keeps each linear score unchanged, giving values that can still fall below 0 or above 1, with 0.5 at a score of 0.
- [x] **The sigmoid maps each linear score into the range 0 to 1, giving values read as class-1 probabilities, with 0.5 at a score of 0.** _(Correct Answer)_
- [ ] The sigmoid maps each linear score to exactly 0 or 1, giving class labels directly, with no probability involved at any score.

### Answer Explanation

Predictions such as 1.3 and -0.2 fall outside the 0 to 1 range, so they cannot be read as probabilities. Logistic regression applies the sigmoid `g(x) = 1 / (1 + e⁻ˣ)` to the linear score, which bounds the result between 0 and 1 so it can be interpreted as the probability of class 1, and the output equals 0.5 when the score is 0, which is the default decision boundary. Leaving the scores unchanged would keep the out-of-range problem. A score of 1 gives a probability above 0.5, not exactly 0.5, and the sigmoid outputs a smooth probability, not a hard 0 or 1 label.

---

### 97. Question

A data scientist wants a node to be split only if it holds at least a chosen number of observations.

**Which hyperparameter sets that limit?**

### Options

- [x] **`min_samples_split`, the minimum number of observations a node must hold before it can be split** _(Correct Answer)_
- [ ] `min_samples_leaf`, the minimum number of observations a leaf node must hold after a split is made
- [ ] `max_depth`, the maximum number of levels of splits from the root to the furthest leaf
- [ ] `max_features`, the number of variables randomly sampled at each split decision

### Answer Explanation

`min_samples_split` is the minimum number of observations required to split a node, so a node holding fewer observations than this value is left as it is. `min_samples_leaf` instead sets the minimum number of observations a leaf node must hold, which is a limit on the result of a split rather than on the node being split. `max_depth` restricts the number of levels from the root to the furthest leaf and says nothing about how many observations a node holds. `max_features` controls how many variables are sampled at each split in a Random Forest and has no bearing on node size.

---

### 98. Question

A bank wants one chat model to answer in the formal tone of a financial analyst for every customer, whatever each customer types.

**In the request, where should this instruction be placed?**

### Options

- [x] **In a system message that defines the role and tone of the assistant** _(Correct Answer)_
- [ ] In a user message that is sent after each customer's own question arrives
- [ ] In the `Content-Type` header next to the `application/json` value
- [ ] In the `model` field of the payload together with the model name

### Answer Explanation

System messages define the role or persona of the AI and strongly shape its behaviour and tone, so a standing instruction such as a formal analyst persona belongs there. A user message is the customer's own query, and appending instructions there is not a persistent role definition. Headers only carry authentication and content type, and the model field only names the model.

---

### 99. Question

A retailer clusters customers with K-Means using `annual_spend`, in thousands of INR, and `monthly_visits`, in single digits, without any scaling.

**What is the likely problem and the standard remedy?**

### Options

- [x] **Annual spend dominates the distances, and the remedy is to standardise both variables with `StandardScaler`** _(Correct Answer)_
- [ ] Monthly visits dominate the distances, and the remedy is to standardise both variables with `StandardScaler`
- [ ] Annual spend dominates the distances, and the remedy is to remove `monthly_visits` from the model
- [ ] Monthly visits dominate the distances, and the remedy is to increase K until the groups separate

### Answer Explanation

K-Means relies on Euclidean distances, so a variable measured in thousands swamps one measured in single digits and biases the clusters. `StandardScaler` transforms each variable to mean 0 and standard deviation 1, giving a common scale that matters particularly for K-Means. The variable with the larger numeric range, not the smaller one, dominates the distances. Dropping `monthly_visits` throws away a useful variable instead of fixing the scale mismatch, and raising K only changes how many groups are formed without correcting the imbalance in how variables count.

---

### 100. Question

A spam filter treats spam as the positive class. A genuine email from a client is wrongly sent to the spam folder.

**Which confusion-matrix cell does this email fall in, and which metric does the error lower?**

### Options

- [ ] True Negative; the error lowers neither metric.
- [ ] False Negative; the error lowers recall.
- [ ] False Positive; the error lowers recall.
- [x] **False Positive; the error lowers precision.** _(Correct Answer)_

### Answer Explanation

The model predicted spam, the positive class, but the email was actually genuine, so it is a false positive. Precision is `TP / (TP + FP)`, so every extra false positive enlarges the denominator and lowers precision. A false negative is the opposite mistake, a spam email let into the inbox, and it is what lowers recall; recall, `TP / (TP + FN)`, does not contain false positives at all. A true negative would require the genuine email to be left in the inbox.

---

### 101. Question

A variable `name` holds the string `"Asha"`.

**Which statement prints exactly `Welcome, Asha` on the screen?**

### Options

- [ ] `print("Welcome, " + {name})`
- [ ] `print("Welcome, {name}")`
- [ ] `print(f"Welcome, name")`
- [x] **`print(f"Welcome, {name}")`** _(Correct Answer)_

### Answer Explanation

An f-string, marked by the `f` before the opening quote, evaluates the expression inside the braces, so `{name}` is replaced by `Asha`. Without the `f` prefix the braces are printed literally, without braces the word `name` is printed as plain text, and a bare `{name}` outside quotes is not text, so joining it to a string raises an error.

---

### 102. Question

A preprocessor with a median `SimpleImputer` on the `income` column is applied as shown.

```python
preprocessor.fit(X_train)
X_train_t = preprocessor.transform(X_train)
X_test_t = preprocessor.transform(X_test)
```

The five training rows have incomes 30000, 40000, 50000, 60000 and 200000. The test set has incomes 20000 and 25000 and one missing income.

**Which statement describes what happens to the missing test income?**

### Options

- [ ] The imputer learns 40,000 from `X_train` and `X_test` together and fills the missing test income with that value.
- [ ] The imputer re-learns 22,500 from `X_test` and fills the missing test income with that value.
- [ ] The imputer learns 76,000 from `X_train` and fills the missing test income with that value.
- [x] **The imputer learns 50,000 from `X_train` and fills the missing test income with that value.** _(Correct Answer)_

### Answer Explanation

The imputer is fitted once, on `X_train` only, so the learned median is the middle of 30000, 40000, 50000, 60000 and 200000, which is 50,000. Calling `transform` on `X_test` reuses that learned value and does not learn anything from the test rows, so the missing test income becomes 50,000. This is what prevents data leakage. A value of 22,500 would require fitting on the test data, 40,000 would require fitting on the training and test rows together, and 76,000 is the mean of the training incomes, which the median strategy does not use.

---

### 103. Question

A developer's RAG function retrieves chunks successfully, yet its answers read like those of an ungrounded LLM and sometimes hallucinate. The prompt template contains the placeholders `{context}` and `{question}`.

```python
def answer(question):
    prompt = template.format(context="", question=question)
    docs = retrieve_context(question, n_results=2)
    return llm.invoke(prompt)
```

**Which diagnosis is correct?**

### Options

- [ ] The `llm.invoke` call needs the embedding model passed in, so the retrieved text cannot be interpreted
- [ ] The function retrieves too few chunks, so the LLM falls back on its own training knowledge for answers
- [ ] The template lacks a placeholder for the question, so the LLM cannot tell what was actually asked of it
- [x] **The prompt is built before retrieval with empty context, so the retrieved chunks never reach the LLM** _(Correct Answer)_

### Answer Explanation

In the generation pipeline the retrieved documents must be injected into the prompt template before the LLM is invoked. Here the prompt is built with an empty context, the retrieval result is stored in `docs` but never used, and the LLM receives a prompt with no grounding, so it answers from its own knowledge. Retrieving two chunks is a normal top-K, the question placeholder is filled with the `question` argument, and the LLM takes a prompt string, not an embedding model.

---

### 104. Question

An analyst computes Pearson correlation coefficients on a hypothetical retail table. Discount rate with profit gives -0.80, sales with quantity gives 0.05, and quantity with profit gives 0.60.

**Which conclusion do these values support?**

### Options

- [ ] Discount and profit are positively correlated, while sales and quantity show almost no linear relationship.
- [ ] Discount and profit have a weak linear relationship, while sales and quantity show a strong positive linear relationship.
- [ ] Discount and profit have a strong negative linear relationship, while quantity and profit have the strongest relationship of the three.
- [x] **Discount and profit have a strong negative linear relationship, while sales and quantity show almost no linear relationship.** _(Correct Answer)_

### Answer Explanation

Pearson's coefficient measures the strength and direction of a linear relationship on a scale from -1 to +1, and values near ±0.8 or beyond indicate a strong relationship. A coefficient of -0.80 is therefore strong, and its negative sign gives the direction: higher discounts go with lower profits. A coefficient of 0.05 sits near 0, which means almost no linear relationship between sales and quantity. The sign does not weaken a coefficient, so -0.80 is stronger than 0.60 and quantity with profit is not the strongest pair, and a negative coefficient cannot describe a positive correlation.

---

### 105. Question

A team wants free embeddings that need no API key or external service for a prototype search over support articles, and plans to use the `sentence-transformers` library.

**Which statements are correct?**

### Options

- [x] **The pre-trained model can be used without an API key or any external paid service** _(Correct Answer)_
- [ ] The model must first be retrained on the team's own articles before it can embed any sentence
- [ ] Each sentence is converted into a vector whose 50,000 dimensions match the size of the vocabulary
- [x] **Each sentence is converted into a 384-dimensional vector by the pre-trained `all-MiniLM-L6-v2` model** _(Correct Answer)_

### Answer Explanation

The `all-MiniLM-L6-v2` sentence transformer is a pre-trained model producing 384-dimensional embeddings, and it works without API keys or external services. The vocabulary of about 50,000 words is the list of words a model can process and is unrelated to the embedding dimension (typically 300–384). A pre-trained model applies what it already learned during training and does not need retraining before it can embed new sentences.

---

### 106. Question

```python
class SupportTicket(BaseModel):
    customer_name: str
    order_number: int
    issue_description: str

ticket = SupportTicket(customer_name="Ravi", order_number="1021", issue_description="Late delivery")
restored = SupportTicket.model_validate_json(ticket.model_dump_json())
```

**What does `restored.order_number` hold, and why?**

### Options

- [x] **The integer `1021`, because the string was converted at creation and the JSON carries that integer** _(Correct Answer)_
- [ ] The string `"1021"`, because `model_validate_json` keeps every value exactly as the text it was originally given
- [ ] A `ValidationError` is raised, because the string `"1021"` supplied at creation cannot be treated as an integer
- [ ] The integer `1021`, because `model_dump_json` converts every field of the ticket into a number before serializing

### Answer Explanation

Pydantic automatically converts compatible types, so the string `"1021"` becomes the integer `1021` when the ticket is created; `model_dump_json` then produces JSON holding that integer, and `model_validate_json` builds a typed object from it, so the restored field is an `int`. The value is not kept as text, creation does not raise an error because the string is convertible, and `model_dump_json` does not convert every field to a number (`customer_name` stays a string).

---

### 107. Question

A RAG system passes the top 3 retrieved chunks and the user query to an LLM. To improve recall, a developer raises the number of retrieved chunks to 15.

**Which outcome is the most reasonable consequence?**

### Options

- [ ] The query embedding gains fifteen times more dimensions, and every similarity search becomes slower
- [x] **More retrieved text must fit in the LLM's context window, and weaker chunks can enter the prompt** _(Correct Answer)_
- [ ] The vector database must be rebuilt, and the stored chunk embeddings must all be recalculated
- [ ] The similarity scores of the best chunks rise, and the ranking of the results is averaged out

### Answer Explanation

Top-k retrieval returns the k chunks with the highest similarity scores, and everything retrieved is combined with the query and passed to the LLM, whose context window limits how much text it can take. Raising k from 3 to 15 therefore adds a lot more text and brings in lower-ranked, less relevant chunks next to the useful ones. The query embedding's dimension is fixed by the embedding model, stored embeddings do not depend on how many results are requested, and similarity scores of individual chunks are unaffected by k.

---

### 108. Question

A search tool computes the cosine similarity between a query embedding and three chunk embeddings and obtains these scores: `Chunk 1 = 0.92`, `Chunk 2 = 0.03`, `Chunk 3 = -0.85`.

**Which reading of the scores is correct?**

### Options

- [ ] Chunk 3 is the most similar, Chunk 1 is nearly unrelated, and Chunk 2 points in the opposite direction
- [x] **Chunk 1 is the most similar, Chunk 2 is nearly unrelated, and Chunk 3 points in the opposite direction** _(Correct Answer)_
- [ ] Chunk 2 is the most similar, Chunk 1 is nearly unrelated, and Chunk 3 is only slightly different
- [ ] Chunk 1 and Chunk 3 are equally similar, and Chunk 2 points in the opposite direction

### Answer Explanation

A cosine similarity near 1 means the vectors point almost the same way (very similar), a value near 0 means they are nearly perpendicular (no relation), and a value near -1 means they are opposite. So Chunk 1 is the closest match, Chunk 2 is nearly unrelated and Chunk 3 is opposite. The size of a negative score does not signal similarity, a value near 0 does not mean identical vectors, and `0.92` and `-0.85` are not equivalent.

---

### 109. Question

Last month a mail gateway used a spam-probability cutoff to flag 200 messages as spam, and a manual check confirmed that 180 of them were spam. The mailboxes held 240 spam messages in total.

**Select every correct statement about the gateway's metrics.**

### Options

- [ ] The F1 score is 0.825, the arithmetic mean of the precision of 0.90 and the recall of 0.75.
- [x] **Recall is 0.75, the share of the 240 spam messages that the gateway successfully flags as spam.** _(Correct Answer)_
- [ ] Lowering the cutoff is expected to raise precision, the share of flagged messages that are spam.
- [x] **Precision is 0.90, the share of the 200 flagged messages that are truly spam in the manual check.** _(Correct Answer)_

### Answer Explanation

Here `TP = 180`, `FP = 200 - 180 = 20` and `FN = 240 - 180 = 60` (the spam messages the gateway let through). Precision is `TP / (TP + FP) = 180 / 200 = 0.90`, and recall is `TP / (TP + FN) = 180 / 240 = 0.75`. F1 is the harmonic mean, `2 × 0.90 × 0.75 / 1.65`, which is about `0.82` and not the `0.825` arithmetic average, because the harmonic mean penalizes the gap between the two. A lower cutoff produces more positive predictions, which raises recall and lowers precision, so it would not be expected to raise precision.

---

### 110. Question

A `City` column holds the values `Pune`, `Delhi` and `Mumbai`.

**After one-hot encoding, how is a row whose city is `Delhi` represented?**

### Options

- [x] **Three binary columns: 1 under Delhi, 0 under Pune and Mumbai.** _(Correct Answer)_
- [ ] One numeric column in which Delhi is stored as the number 2.
- [ ] Three binary columns, with 1 under all three city names.
- [ ] Three binary columns, with 0 under Delhi and 1 under Pune and Mumbai.

### Answer Explanation

One-hot encoding turns each category into its own column holding `0` or `1`, so a Delhi row has `1` in the Delhi column and `0` in the Pune and Mumbai columns, and the original text information is kept as binary indicators. Storing the city as a single number is a different, ordinal-style encoding. Setting all three columns to `1` would mark the row as belonging to every city at once. A single binary column cannot separate Pune from Mumbai, so it loses information that one-hot encoding preserves.

---

### 111. Question

A student collects facts about NumPy arrays.

**Pick every fact that holds.**

### Options

- [x] **`np.zeros((2, 3))` creates an array with 2 rows and 3 columns filled with zeros** _(Correct Answer)_
- [ ] `np.argmax(A)` returns the largest value in `A` rather than its position
- [x] **`temps > 35` creates a Boolean mask with one `True` or `False` per element** _(Correct Answer)_
- [ ] `A + 5` raises an error unless `5` is first wrapped in a same-shaped array

### Answer Explanation

A comparison on an array produces a Boolean mask with one entry per element, and `np.zeros((2, 3))` creates an array with 2 rows and 3 columns filled with zeros. `np.argmax` returns the index of the maximum rather than the value itself, and adding a scalar to an array simply adds it to every element without any wrapping.

---

### 112. Question

A retail table has a continuous `Sales` column. A `plt.bar()` plot of the raw `Sales` values produces hundreds of thin bars and says little about how the values are spread.

**Which call groups the values into bins to show their distribution?**

### Options

- [x] **`plt.hist()`** _(Correct Answer)_
- [ ] `plt.barh()`
- [ ] `plt.plot()`
- [ ] `plt.pie()`

### Answer Explanation

A histogram groups continuous values into bins and shows how many values fall in each bin, which is exactly a distribution view. Bar charts, whether vertical or horizontal, compare totals or averages across discrete categories, so drawing each raw value as its own bar gives no distribution. A line plot connects points in order, and a pie chart shows shares of a whole; neither bins a continuous column.

---

### 113. Question

Embeddings are known for relationships such as `King - Man + Woman ≈ Queen`.

**What does this relationship illustrate about an embedding space?**

### Options

- [x] **Related words sit at positions whose vectors have meaningful mathematical relationships, and arithmetic on them reflects meaning** _(Correct Answer)_
- [ ] Each word is stored as a count of its occurrences in a document, and arithmetic on the counts reflects grammar rules
- [ ] The model keeps a dictionary of word definitions, and arithmetic on the definitions builds new words from old ones
- [ ] Every vector is scaled to unit length, and arithmetic on the vectors makes all words equally similar to each other

### Answer Explanation

In an embedding space each word is a point in a multi-dimensional space, and semantically related words have mathematical relationships, so vector arithmetic such as `King - Man + Woman` lands near `Queen`. Storing occurrence counts describes a document-term matrix, not embeddings. Embedding models are pre-trained neural networks and do not join stored definitions. Normalizing to unit length does not make all word pairs equally similar.

---

### 114. Question

A loan-default model is tested on 800 applicants, of whom 160 actually default on their loans, and defaulting is the positive class. At a cutoff of 0.5 the recall is 0.75 and the precision is 0.60.

**How many applicants who do not default does the model wrongly flag as defaulters? Enter a whole number.**

### Options

- **Correct Answer:** `80`

### Answer Explanation

`Recall = TP / (TP + FN)` and the 160 actual defaulters make up `TP + FN`, so `TP = 0.75 × 160 = 120`. `Precision = TP / (TP + FP) = 0.60`, so the number of flagged applicants `TP + FP` is `120 / 0.60 = 200`. The false positives are the flagged applicants who do not default: `FP = 200 - 120 = 80`.

---

### 115. Question

A RAG service indexes 3 documents of 40 chunks each through its offline pipeline, and the stored embeddings are reused for every later query. After some time a fourth document of 40 chunks is added through the same offline pipeline. Over its whole life the service answers 25 user queries, each embedded once by the same embedding model, and for each query it retrieves the top 3 chunks from the vector database.

**Counting every text passed to the embedding model, how many embedding computations are performed in total?**

### Options

- **Correct Answer:** `185`

### Answer Explanation

The offline pipeline embeds every chunk once and the stored embeddings are reused for all later queries: 4 documents of 40 chunks give 160 chunk embeddings. Each of the 25 user queries is embedded once with the same embedding model, adding 25 computations. The retrieved top 3 chunks are read from the vector database with their stored embeddings, so they are not embedded again. The total is `160 + 25`, which is `185`.

---

### 116. Question

A fully grown decision tree scores 100% on its training data but noticeably lower on test data.

**Which feature of how the tree is built explains this gap?**

### Options

- [ ] It stops splitting once `max_depth` is reached, which leaves too few splits to capture the pattern
- [ ] It averages the votes of many trees built on bags of observations, which fits the training data too closely
- [ ] It draws a random subset of variables at every split, which hides the useful variables from the tree
- [x] **It keeps splitting as long as any reduction in Gini impurity is available, which allows very deep trees** _(Correct Answer)_

### Answer Explanation

A decision tree is a greedy algorithm: it automatically picks variables and split points and continues splitting as long as there is any reduction in Gini impurity, even a minimal one such as 0.01. This produces very deep trees that reach very high training accuracy but generalise poorly to test data. Averaging many trees over bags of observations is how a Random Forest works, and it reduces overfitting rather than causing it. Random variable sampling at each split is likewise a Random Forest device for diversity. A depth cap prevents the tree from growing too deep, so it controls overfitting rather than producing it.

---

### 117. Question

A program stores the latitude and longitude of a warehouse, and these two values must not be changed accidentally after they are created.

**Which data type fits best?**

### Options

- [ ] A set, built with the `set()` function
- [ ] A list, written with square brackets
- [x] **A tuple, written with round brackets** _(Correct Answer)_
- [ ] A dictionary, written with curly braces

### Answer Explanation

A tuple is immutable, so its elements cannot be reassigned after creation, which suits a fixed pair such as latitude and longitude. Lists, sets and dictionaries are all mutable, so any of them would allow the values to be modified later.

---

### 118. Question

A code reviewer checks claims about list, tuple and string behaviour in a teaching document.

**Mark every claim that holds true in Python.**

### Options

- [ ] A string can be modified in place after creation, like a list
- [ ] `list.insert(2, 'x')` places `'x'` at the end of the list
- [x] **`a, b = (4, 9)` assigns `4` to `a` and `9` to `b` in one statement** _(Correct Answer)_
- [x] **`list.pop()` removes and returns the last element of the list** _(Correct Answer)_

### Answer Explanation

`pop()` without an argument removes and returns the last element, and a tuple can be unpacked into several variables in a single statement. `insert(2, 'x')` places the value at position 2 rather than at the end, and strings are immutable, so they cannot be changed in place the way a list can.

---

### 119. Question

A team budgets the cost of sending a 2,000-word contract to an LLM that is priced per million tokens. An intern estimates 2,000 tokens, assuming one word is one token.

**Which assessment is correct?**

### Options

- [ ] The estimate may be too high; embeddings merge neighbouring words into one token before pricing
- [ ] The estimate is exactly right; every word maps to one token, and all models share one tokenizer
- [x] **The estimate may be too low; long words can split into several tokens, and each model has its own tokenizer** _(Correct Answer)_
- [ ] The estimate is exactly right; the context window, not the tokenizer, decides how many tokens a text uses in a model

### Answer Explanation

A token is the basic unit the model processes and is not always a complete word, because large words can be split into multiple tokens, as with a word broken into two parts. Each model also uses its own tokenizer, depending on its vocabulary size and language coverage, so the same contract can produce different token counts in different models. Since pricing is calculated per million tokens, the estimate should be based on the model's own token count and may exceed the word count. Embeddings are produced after tokenization and do not merge words into tokens. The context window only caps how many tokens can be processed at once and does not determine how a text is split.

---

### 120. Question

A RAG chatbot has a vector database built from last quarter's documents. A new product manual arrives, and the LLM itself must stay untouched.

**Which procedure lets the chatbot answer questions about the manual?**

### Options

- [ ] Convert the whole manual into one single embedding with a different embedding model, and overwrite the embeddings already stored
- [ ] Retrain the LLM on the manual so that it memorizes the content, and discard last quarter's embeddings from the vector database entirely
- [x] **Split the manual into chunks, embed each with the same embedding model, and store the embeddings and metadata in the vector database** _(Correct Answer)_
- [ ] Split the manual into chunks, submit every chunk to the LLM as a separate query, and cache the generated replies for later use

### Answer Explanation

The offline pipeline divides source documents into chunks, converts each chunk into an embedding with the embedding model, and stores the embeddings with metadata in the vector database; the same model used for queries keeps embeddings compatible, and the LLM never needs retraining. Retraining is cost-prohibitive and deleting existing embeddings would lose old knowledge. One embedding for a whole manual loses context, and a different model breaks compatibility with the stored vectors. Sending chunks to the LLM as queries and caching replies is not retrieval at all.

---

### 121. Question

A company has analysts waiting for clean data, but nobody has set up the pipelines that move raw data into storage in a usable form.

**Which role is responsible for building those pipelines and handling the data storage?**

### Options

- [x] **Data Engineer** _(Correct Answer)_
- [ ] Data Analyst
- [ ] ML Engineer
- [ ] Data Scientist

### Answer Explanation

A Data Engineer builds data pipelines and handles data storage, which is exactly the gap in the scenario. A Data Analyst explores, visualizes and reports on data that already exists, an ML Engineer focuses on productionizing ML models, and a Data Scientist develops model training, evaluation and deployment, so none of those roles owns the pipeline work.

---

### 122. Question

A dashboard sheet needs two `VLOOKUP`s. The first retrieves each customer's city from the Customers table using the customer ID, and the IDs are not in sorted order. The second assigns a discount band from a small table whose lower limits `0`, `50,000` and `100,000` are sorted in ascending order, using each order amount to find the band whose limit it has reached.

**How should the final argument of each `VLOOKUP` be set?**

### Options

- [ ] City lookup: `FALSE`; band lookup: `FALSE`.
- [ ] City lookup: `TRUE`; band lookup: `FALSE`.
- [x] **City lookup: `FALSE`; band lookup: `TRUE`.** _(Correct Answer)_
- [ ] City lookup: `TRUE`; band lookup: `TRUE`.

### Answer Explanation

Customer IDs must match exactly, so the city lookup uses an exact match (`FALSE`); an approximate match on unsorted IDs can return the wrong row. The band lookup is a range-based lookup on a sorted table, where an amount such as `75,000` has to land in the band whose lower limit it has reached, and that is the case approximate match (`TRUE`) is made for. An exact match on the band table would only succeed for amounts exactly equal to `0`, `50,000` or `100,000` and fail for every other amount.

---

### 123. Question

A login check must pass only when the email is valid and the password has at least 8 characters. The variable `email_valid` is a Boolean and `password_length` is an integer.

**Which condition expresses the rule?**

### Options

- [ ] `email_valid and password_length > 8`
- [ ] `email_valid or password_length >= 8`
- [x] **`email_valid and password_length >= 8`** _(Correct Answer)_
- [ ] `not email_valid and password_length >= 8`

### Answer Explanation

The `and` operator returns `True` only when both operands are true, so the email must be valid and the length must reach 8, and `>=` includes exactly 8. The `or` version passes when only one condition holds, the `>` version wrongly rejects a password of exactly 8 characters, and the `not` version accepts only invalid emails.

---

### 124. Question

A bank builds a model to flag loan applicants who will default, with default as the positive class. Wrongly rejecting a good applicant costs the bank INR 2,000 in lost margin, while approving an applicant who then defaults costs INR 80,000.

**Which framing step best fits this situation?**

### Options

- [x] **Define the success metric to penalize missed defaulters (false negatives) more heavily than wrongly rejected applicants.** _(Correct Answer)_
- [ ] Define the success metric as overall accuracy alone, treating both kinds of error as equally important.
- [ ] Define the success metric to penalize wrongly rejected applicants (false positives) more heavily than missed defaulters.
- [ ] Define the success metric from the target variable only, without considering what either error costs.

### Answer Explanation

Problem framing asks what a wrong prediction costs, and the success metric must be aligned with that business impact. Here a missed defaulter is a false negative costing INR 80,000, forty times the INR 2,000 cost of a false positive, so the metric should penalize false negatives more heavily. Overall accuracy treats both errors alike, which ignores the cost gap. Penalising false positives more is the reverse of the cost structure, and picking the metric from the target variable alone skips the cost question the framing checklist requires.

---

### 125. Question

Four pairs of two-dimensional vectors are compared with cosine similarity, `cos(θ) = (A · B) / (||A|| × ||B||)`.

**Which pair has a cosine similarity of exactly 1?**

### Options

- [ ] `A = (3, 0)` and `B = (0, 5)`
- [ ] `A = (1, 2)` and `B = (2, 1)`
- [x] **`A = (2, 4)` and `B = (1, 2)`** _(Correct Answer)_
- [ ] `A = (1, 1)` and `B = (-1, -1)`

### Answer Explanation

For `A = (2, 4)` and `B = (1, 2)` the dot product is `10` and the norms are `√20` and `√5`, whose product is `10`, so the cosine similarity is exactly `1`: the vectors point the same way even though their lengths differ. The pair `(1, 2)` and `(2, 1)` gives `4` divided by `5`, which is `0.8`. The pair `(3, 0)` and `(0, 5)` has a dot product of `0`, so the similarity is `0`. The pair `(1, 1)` and `(-1, -1)` gives `-2` divided by `2`, which is `-1`.
