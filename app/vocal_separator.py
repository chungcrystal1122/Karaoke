from audio_separator.separator import Separator
import os

def split_vocals(input_file, output_folder="separated"):

    # Initialize the Separator class with custom parameters
    separator = Separator(
        output_dir=output_folder,
        ensemble_algorithm='avg_wave'
    )

    # List of models to ensemble
    models = [
        'UVR-MDX-NET-Inst_HQ_3.onnx',
        'UVR_MDXNET_KARA_2.onnx'
    ]

    separator.load_model(model_filename=models)

    output_files = separator.separate(input_file)
    return output_files