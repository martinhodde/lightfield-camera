import lightfield

if __name__ == "__main__":

    # get lists of images and associated offsets
    ims, offsets = lightfield.get_ims_offsets('data/chess')
    # depth refocusing
    lightfield.depth_refocus(ims, offsets, -0.4, 0.6, 'chess')
    # aperture adjustment
    lightfield.aperture_adjust(ims, offsets, 800, 1400, 'chess')
    # interactive refocusing (requires user input)
    lightfield.interactive_refocus(ims, offsets, 'chess')
