# How it works

line_total owns line validation and multiplication. invoice validates its own policy input and sums every line before applying the floor. This keeps a large voucher from hiding invalid items. Applying a voucher per line would over-discount. Integer cents avoid fractional arithmetic.
