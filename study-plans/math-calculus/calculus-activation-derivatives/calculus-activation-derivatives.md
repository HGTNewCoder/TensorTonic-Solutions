# Derivatives of Common Activation Functions

An activation changes the signal passed to the next layer. Its derivative tells us how sensitive that signal is to a small change in the input. During backpropagation, this local slope multiplies the gradient coming from the next layer.

## Bounded activations flatten out

For an input $x$, let $s=\sigma(x)$ be the sigmoid output. Differentiating the reciprocal in the sigmoid gives

$$
\sigma'(x)=\frac{e^{-x}}{(1+e^{-x})^2}.
$$

One factor of the denominator pairs with the numerator to give $1-s$. The other gives $s$ when inverted. This explains why the slope is largest halfway between zero and one and small near either endpoint.

At $x=\log 3$ using the natural logarithm, $s=3/4$. The slope is $(3/4)(1/4)=3/16$. A small input increase of $0.01$ raises the output by roughly $0.001875$.

The hyperbolic tangent ranges from $-1$ to $1$ in the limit. Its steepest slope is one at the origin, and its slope approaches zero at both ends. Equal distances to either side of zero give the same slope for both sigmoid and tanh.

## A hard switch and a soft gate

ReLU keeps positive inputs unchanged and maps negative inputs to zero. The two branches have different slopes at their meeting point. A chosen value at the corner lets backpropagation proceed even though the ordinary derivative there is undefined.

Swish multiplies the input by a smooth sigmoid gate. A change in the input affects both the value passing through and how far the gate opens. The product rule accounts for both effects. At zero the input itself vanishes, so only the direct change through the half-open gate contributes. The resulting slope is $1/2$.