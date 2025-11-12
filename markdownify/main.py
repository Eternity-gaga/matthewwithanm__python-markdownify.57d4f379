#!/usr/bin/env python

import argparse
import sys

from markdownify import markdownify, ATX, ATX_CLOSED, UNDERLINED, \
    SPACES, BACKSLASH, ASTERISK, UNDERSCORE


def main(argv=sys.argv[1:]):
    """TODO: Implement this function"""
    parser = argparse.ArgumentParser(description='Convert HTML to Markdown')
    parser.add_argument('input', nargs='?', type=argparse.FileType('r'),
                       default=sys.stdin, help='Input file (default: stdin)')
    parser.add_argument('--heading-style', choices=['atx', 'atx_closed', 'underlined'],
                       default='atx', help='Heading style (default: atx)')
    parser.add_argument('--bullet-list-marker', choices=['-', '*', '+'],
                       default='-', help='Bullet list marker (default: -)')
    parser.add_argument('--strong-em-symbol', choices=['*', '_'],
                       default='*', help='Symbol for strong/em (default: *)')
    
    args = parser.parse_args(argv)
    
    heading_style = {
        'atx': ATX,
        'atx_closed': ATX_CLOSED,
        'underlined': UNDERLINED
    }[args.heading_style]
    
    bullet_list_marker = {
        '-': SPACES,
        '*': ASTERISK,
        '+': BACKSLASH
    }[args.bullet_list_marker]
    
    strong_em_symbol = {
        '*': ASTERISK,
        '_': UNDERSCORE
    }[args.strong_em_symbol]
    
    html = args.input.read()
    markdown = markdownify(
        html,
        heading_style=heading_style,
        bullet_list_marker=bullet_list_marker,
        strong_em_symbol=strong_em_symbol
    )
    
    print(markdown)


if __name__ == '__main__':
    main()
