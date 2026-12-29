# AI on Chip | INT8 arithmetic and CPU kernels

**SystemVerilog · C · Python** &nbsp; / &nbsp; NCKU coursework

I implemented an INT8 processing element in SystemVerilog and optimized four quantized CPU kernels in C. The PE passed **256 output checks** across two simulations. The CPU kernels used **56.07–75.95% fewer cycles** than their respective baselines.

The same representation choice matters in both designs. An activation byte of 128 represents zero, so the PE must center it before multiplication and the CPU convolution must use 128 at the padded image border.

## 01 &nbsp; Processing element

The input tensor represents real zero with the byte 128. Toggling its most significant bit and interpreting the result as signed converts every input byte to its centered value. The PE multiplies signed 8-bit activations and weights and accumulates partial sums in 32 bits.

| Input byte | After XOR with 0x80 | Signed activation |
|---:|---:|---:|
| 0 | 0x80 | −128 |
| 127 | 0xFF | −1 |
| 128 | 0x00 | 0 |
| 255 | 0x7F | 127 |

The two archived PE simulations (pe0 and pe1) each passed 128 output comparisons across 32 rows and 4 columns. This covers the individual PE. Array-level verification, synthesis and timing remain outside the scope of these results.

## 02 &nbsp; Quantized CPU inference

For each 2 × 2 pooling window, four convolution outputs share a filter. The fused kernel reuses weights across four accumulators. Padding the input with 128 also moves boundary checks out of the inner loop. Other changes include reusing row pointers and unrolling the 3 × 3 case.

| CPU operator | Original cycles¹ | Optimized cycles¹ | Reduction¹ | Report reduction² |
|---|---:|---:|---:|---:|
| Conv + ReLU + MaxPool | 1,395,164,982 | 335,553,950 | 75.95% | 76.34% |
| Conv + ReLU | 1,388,421,224 | 605,465,794 | 56.39% | 56.58% |
| Linear + ReLU | 10,068,040 | 4,400,418 | 56.29% | 56.32% |
| Linear | 10,402,400 | 4,569,638 | 56.07% | 56.28% |

¹ Saved CPU test logs. All eight original and optimized test outputs passed.  
² Lab report. The two records differ slightly, so each percentage uses the baseline from its own record.

The fused operator had the largest reduction in both records. The benchmark combines optimizations and measures individual operators. It cannot isolate fusion's contribution or predict end-to-end latency.

## Check the results

Run `python check.py` with Python 3.9+ and the standard library. It checks all possible activation bytes against subtraction and recomputes both columns from [cycles.csv](cycles.csv). This portfolio documents AOC Labs 3–4. The original course RTL, test vectors and simulator are excluded.
