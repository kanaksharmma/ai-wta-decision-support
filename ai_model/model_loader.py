import torch

from ai_model.gat_model import GATModel


class ModelLoader:

    _model = None

    @classmethod
    def get_model(cls):

        if cls._model is None:

            device = torch.device(
                "cuda"
                if torch.cuda.is_available()
                else "cpu"
            )

            model = GATModel().to(device)

            model.load_state_dict(

                torch.load(
                    "models/gat_model.pth",
                    map_location=device
                )

            )

            model.eval()

            cls._model = model

        return cls._model