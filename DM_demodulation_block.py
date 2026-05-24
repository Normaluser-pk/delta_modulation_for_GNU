"""
Embedded Python Blocks:

Each time this file is saved, GRC will instantiate the first class it finds
to get ports and parameters of your block. The arguments to __init__  will
be the parameters. All of them are required to have default values!
"""

import numpy as np
from gnuradio import gr


class blk(gr.sync_block):
    """Delta Demodulation"""

    def __init__(self, delta=1.0):
        gr.sync_block.__init__(
            self,
            name='Delta demodulation',
            in_sig=[np.float32],   # only binary input needed
            out_sig=[np.float32]
        )

        self.delta = delta
        self.l_val = 0.0

    def work(self, input_items, output_items):
        inp = input_items[0]
        out = output_items[0]

        for i in range(len(inp)):
            if inp[i] >= 1:     # bit = 1 → increase
                self.l_val += self.delta
            else:               # bit = 0 → decrease
                self.l_val -= self.delta

            out[i] = self.l_val

        return len(inp)
