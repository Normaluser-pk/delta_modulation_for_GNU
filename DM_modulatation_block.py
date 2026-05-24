"""
Embedded Python Blocks:

Each time this file is saved, GRC will instantiate the first class it finds
to get ports and parameters of your block. The arguments to __init__  will
be the parameters. All of them are required to have default values!
"""

import numpy as np
from gnuradio import gr


class blk(gr.sync_block): # other base classes are basic_block, decim_block, interp_block
    """Delta Modulation"""

    def __init__(self, delta=1.0): # only default arguments here
      """Embedded Python Block example - a simple multiply const"""
        gr.sync_block.__init__(
            self,
            name='Delta Modulation',
            in_sig=[np.float32],
            out_sig=[np.float32, np.float32]
        )
        # if an attribute with the same name as a parameter is found,
        # a callback is registered (properties work, too).
        self.delta = delta
        self.l_val = 0.0

    def work(self, input_items, output_items):
        inp = input_items[0]
        out = output_items[0]
        binary = output_items[1]

        for i in range(len(inp)):
            if inp[i] >= self.l_val:
                bit = 1.0
                self.l_val += self.delta
            else:
                bit = 0.0
                self.l_val -= self.delta

            out[i] = self.l_val
            binary[i] = bit

        return len(inp)
