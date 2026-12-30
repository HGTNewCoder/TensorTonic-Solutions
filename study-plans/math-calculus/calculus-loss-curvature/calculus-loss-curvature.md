# Higher-Order Derivatives & Loss Curvature

A loss tells you how costly a prediction is. Its **gradient** tells you which way to move the prediction to reduce that cost. Its **curvature** tells you how quickly that gradient changes as you move. Two losses can point in the same direction yet respond very differently to the same change in prediction.

## Reading the slope of a gradient

Keep the target $y$ fixed and vary one prediction $\hat{y}$. On the loss curve, a positive slope means that increasing the prediction raises the loss. A negative slope means that increasing the prediction lowers it.

Now look at the gradient curve. Its slope is the second derivative of the loss. Write $g$ for the gradient and $h$ for the second derivative, both evaluated at the current prediction. For a small change $s$ in a smooth region, the new gradient is approximately

$$
L'(\hat{y}+s) \approx g + hs.
$$

If $h$ is large, a small move can change the gradient substantially. If $h$ is zero, the gradient can still be nonzero. A straight, sloping line is a good example.

## Squared error bends equally everywhere

The residual $r=\hat{y}-y$ is the signed distance from the target. Squared error assigns a loss of $r^2$. Moving the prediction by $s$ changes the loss by

$$
(r+s)^2-r^2 = 2rs+s^2.
$$

The first term depends on where you started. The second term is the same for any starting point. This is why the slope grows with the residual while the curvature stays constant at $2$.

The exercise considers each prediction separately. Averaging the losses over a batch would introduce an extra scaling factor.

## Cross-entropy depends on which label is correct

Let $p=\hat{y}$ be the predicted probability of label $1$, strictly between zero and one. For a binary target, the probability assigned to the correct label is $q=p$ when $y=1$ and $q=1-p$ when $y=0$.

In both cases the loss is $-\log q$. The slope of this function with respect to $q$ is $-1/q$. Changing from $q$ back to $p$ reverses the slope for label $0$. The second derivative involves that sign twice, so the curvature with respect to $p$ is $1/q^2$ for either label.

At $p=0.5$, both labels give curvature $4$, twice that of squared error. Now consider the same prediction of $0.9$ for two different examples.

- For **label 1**, the correct label receives probability $0.9$. The curvature is about $1.23$, below that of squared error.
- For **label 0**, the correct label receives probability $0.1$. The curvature is $100$, far above that of squared error.

As a prediction approaches the correct label, the curvature approaches $1$. It grows without bound when the model becomes increasingly confident in the wrong label.

## Huber loss limits the effect of large errors

Huber loss uses half the squared residual near the target. Its gradient there is the residual itself. At a distance $\delta$ from the target, the loss switches to a straight line with the same slope as the curve it meets.

On the left, the gradient stays at $-\delta$. On the right, it stays at $+\delta$. A larger error still increases the loss, but it no longer increases the magnitude of the gradient. This limits the influence of an outlier on an update.

Inside the threshold, the gradient has slope $1$. Outside, it has slope $0$. Exactly at the threshold, the gradient is continuous but its two slopes disagree, so the ordinary second derivative is undefined. The exercise uses the quadratic side at equality as a convention.

## The variable you differentiate matters

Here the derivatives describe changes in the **prediction**. A neural network often produces a raw score $z$, called a logit, and then converts it to a probability with a sigmoid. That conversion changes the curvature.

For binary cross-entropy the curvature with respect to the logit is $p(1-p)$. It peaks at $p=0.5$ and tends to zero at either extreme. The same loss can therefore have very high curvature with respect to a probability and very low curvature with respect to a logit. When interpreting a training update, first check which quantity the optimizer is changing.