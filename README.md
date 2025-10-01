# ComfyUI ListHelper

A collection of custom nodes for ComfyUI that provides enhanced list manipulation and AI integration capabilities.

## Features

This extension provides various nodes for working with lists in ComfyUI workflows:

- **List Manipulation**: Combine, split, filter, and transform lists
- **Number Generation**: Generate lists of numbers with various patterns
- **Text Processing**: Split and process text using delimiters
- **Audio Processing**: Combine and manipulate audio file lists
- **AI Integration**: Enhanced prompts and data processing for AI workflows

## Installation

1. Clone this repository into your ComfyUI `custom_nodes` directory:
   ```bash
   cd ComfyUI/custom_nodes
   git clone https://github.com/panchovial-max/ComfyUI-ListHelper.git
   ```

2. Install dependencies:
   ```bash
   cd ComfyUI-ListHelper
   pip install -r requirements.txt
   ```

3. Restart ComfyUI

## Usage

After installation, you'll find the new nodes in the ComfyUI interface under the "ListHelper" category.

### Available Nodes

- **NumberListGenerator**: Generate lists of numbers with customizable parameters
- **PromptSplitByDelimiter**: Split text content using customizable delimiters
- **AudioListCombine**: Combine multiple audio files into a single output
- **ListFilter**: Filter lists based on various criteria
- **ListTransform**: Transform list elements using custom functions

## Examples

Check the `examples/` directory for sample workflows demonstrating how to use these nodes.

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

Inspired by the ComfyUI community and various list manipulation needs in AI workflows.
