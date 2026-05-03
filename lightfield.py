import glob
import argparse

import numpy as np
import matplotlib.pyplot as plt
import skimage as sk
import skimage.io as skio
import imageio

def depth_refocus(ims, offsets, start, end, name):
    """
    Average all shifted images at each alpha depth scale. Accumulate results
    in a gif sequence to simulate depth refocusing effect.
    """

    u_center, v_center = offsets[len(offsets) // 2]
    refocuses = []
    for i, alpha in enumerate(np.linspace(start, end, 14)):
        ims_shifted = []
        for im, offset in zip(ims, offsets):
            u, v = offset
            u_shift, v_shift = int(alpha * (u - u_center)), int(alpha * (v - v_center))
            ims_shifted.append(np.roll(im, (u_shift, v_shift), axis=(0, 1)))

        refocuses.append(np.mean(ims_shifted, axis=0))
        print(f'Frame {i + 1} complete.')
    
    imageio.mimsave(f'out/{name}_depth_refocus.gif',
                    [sk.img_as_ubyte(np.clip(f, 0, 1)) for f in refocuses], fps=7)

def interactive_refocus(ims, offsets, name):
    """
    Create depth refocusing effect corresponding to the point in the input
    image clicked by the user.
    """

    # show middle image for input
    im_center = ims[len(ims) // 2]
    plt.imshow(im_center)
    pt = plt.ginput(n=1, timeout=0)
    plt.close('all')
    
    # define alpha proportional to height of clicked point
    u_center, v_center = offsets[len(offsets) // 2]
    alpha = pt[0][1] / im_center.shape[0]
    ims_shifted = []
    for im, offset in zip(ims, offsets):
        u, v = offset
        u_shift, v_shift = int(alpha * (u - u_center)), int(alpha * (v - v_center))
        ims_shifted.append(np.roll(im, (u_shift, v_shift), axis=(0, 1)))

    im_out = np.mean(ims_shifted, axis=0)
    plt.imshow(im_out)
    plt.scatter(pt[0][0], pt[0][1], c='red')
    plt.draw()
    plt.savefig(f'out/{name}_interactive_refocus.jpg')
    plt.close('all')

def aperture_adjust(ims, offsets, height, width, name):
    """
    Compute average images over increasingly large windows about the center
    of the camera array to simulate an aperture adjustment effect.
    """
    
    u_center, v_center = offsets[len(offsets) // 2]
    dim = int(np.sqrt(len(ims)))
    ims, offsets = np.array(ims).reshape(dim, dim, height, width, 3), np.array(offsets).reshape(dim, dim, 2)
    c, alpha = dim // 2, 0.5
    adjustments = []

    for r in range(9):
        # extract subarray from camera grid based on radius
        curr_ims = ims[c - r : c + r + 1, c - r : c + r + 1].reshape(-1, height, width, 3)
        curr_offsets = offsets[c - r : c + r + 1, c - r : c + r + 1].reshape(-1, 2)
        ims_shifted = []
        for im, offset in zip(curr_ims, curr_offsets):
            u, v = offset
            u_shift, v_shift = int(alpha * (u - u_center)), int(alpha * (v - v_center))
            ims_shifted.append(np.roll(im, (u_shift, v_shift), axis=(0, 1)))

        adjustments.append(np.mean(ims_shifted, axis=0))
        print(f'Frame {r + 1} complete.')
    
    imageio.mimsave(f'out/{name}_aperture_adjust.gif',
                    [sk.img_as_ubyte(np.clip(f, 0, 1)) for f in adjustments], fps=5)

def get_ims_offsets(imdir):
    """
    Return a list of images located in the provided directory, and a list of
    their vertical and horizontal camera offsets.
    """

    ims, offsets = [], []
    for impath in sorted(glob.glob(imdir + '/*')):
        # load image
        im = sk.img_as_float32(skio.imread(impath))
        # extract offset values
        vals = impath.split('_')
        du, dv = float(vals[3]), float(vals[4])
        ims.append(im)
        offsets.append((du, dv))
    
    return ims, offsets

if __name__ == "__main__":
    # parse command-line arguments
    parser = argparse.ArgumentParser(description='Lightfield Camera.')
    parser.add_argument('imdir', type=str, help='Directory path containing image data.')
    parser.add_argument('-range', type=float, nargs=2, help='Depth range (alpha bounds).')
    parser.add_argument('-dims', type=int, nargs=2, help='Height/width of images.')
    parser.add_argument('-d', action='store_true', help='Apply depth refocusing.')
    parser.add_argument('-i', action='store_true', help='Apply interactive refocusing.')
    parser.add_argument('-a', action='store_true', help='Apply aperture adjustment.')
    args = parser.parse_args()

    ims, offsets = get_ims_offsets('data/' + args.imdir)
    if args.d:
        start, end = args.range
        depth_refocus(ims, offsets, start, end, args.imdir)
    elif args.i:
        interactive_refocus(ims, offsets, args.imdir)
    elif args.a:
        height, width = args.dims
        aperture_adjust(ims, offsets, height, width, args.imdir)
