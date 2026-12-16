validation_loss=[
    0.85,0.65,0.45,0.35,0.40,0.50,0.65


]

patience=2

best_loss=float('inf')

epoch_without_imporvemnt=0

for epoch,loss in enumerate(validation_loss,start=1):
    print("Epoch ",epoch,"Validation loss ",loss)

    if loss<best_loss:
        best_loss=loss

        epoch_without_imporvemnt=0

    else:
        epoch_without_imporvemnt+=1

    if epoch_without_imporvemnt>patience:
        print("early stopping triggered ")
        break
print("best validation loss : ",best_loss)